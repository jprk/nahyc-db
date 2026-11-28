import csv
import math
import io
import json
import os
import pathlib
import subprocess
import sys
from xml.etree.ElementTree import Element, SubElement, tostring

import pymysql
from dotenv import load_dotenv
from flask import (Flask, render_template, request, g, send_file, abort, Response, url_for, session, make_response,
                   has_request_context,
                   redirect)

app = Flask(__name__)

# DocumentVersion.lifecycle_state in Czech — the states of doc/DATABASE_SCOPE.md
# odstavec 5 (src/tools/document_states.py keeps the same list).
LIFECYCLE_LABELS = {"active": "účinný", "superseded": "nahrazený", "draft": "připravovaný",
                    "promulgated": "vyhlášený, dosud neúčinný", "repealed": "zrušený"}
app.jinja_env.globals["lifecycle_labels"] = LIFECYCLE_LABELS

REPO_ROOT = pathlib.Path(__file__).resolve().parent.parent
FULLTEXT_DIR = (REPO_ROOT / "data" / "fulltext").resolve()
# GitHub issue #2: the clean, sanitized text that src/tools/extract_fulltext.py
# derives from the raw downloads in FULLTEXT_DIR (same relative paths).
CLEAN_TEXT_DIR = (REPO_ROOT / "data" / "fulltext_clean").resolve()
load_dotenv(REPO_ROOT / ".env")

# doc/PLAN.md §42, 2026-09-18: signs the editor-login session cookie
# (app/admin.py) — every other route in this file is read-only and
# never touches `session`, so this was never needed before.
app.secret_key = os.environ["SECRET_KEY"]

# This file itself runs two different ways — a directly-executed script
# (`.venv/bin/python app/app.py`) or a package import (`wsgi.py`'s
# `from app.app import app`) — which put different directories on
# `sys.path`. Explicitly ensuring this file's own directory is on
# `sys.path` before a bare sibling import makes `admin.py` resolve
# identically either way (same convention `src/tools/*.py` already uses
# for its own sibling imports).
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from admin import admin_bp  # noqa: E402
import candidates_admin  # noqa: E402,F401  (registers the /admin/candidates pages on admin_bp)
import catalog_filters  # noqa: E402
import drafts_admin  # noqa: E402,F401  (registers the /admin/drafts pages on admin_bp)
import vocabulary  # noqa: E402  (src/tools, on sys.path through admin.py)
import publication  # noqa: E402  (src/tools: documents not public until complete, issue #49)

app.register_blueprint(admin_bp, url_prefix="/admin")


def read_git_head(repo_root):
    """The short commit hash (and branch) of the working tree, read from the files
    of .git without running git — for a web server whose user may not run git in a
    repository it does not own ("dubious ownership"). A worktree's .git is a file
    pointing to its git directory. None when there is no repository."""
    git = pathlib.Path(repo_root) / ".git"
    try:
        if git.is_file():
            git = (git.parent / git.read_text(encoding="utf-8").split(":", 1)[1].strip()).resolve()
        head = (git / "HEAD").read_text(encoding="utf-8").strip()
        if not head.startswith("ref:"):
            return head[:7]
        ref = head.split(":", 1)[1].strip()
        common = git
        if (git / "commondir").is_file():
            common = (git / (git / "commondir").read_text(encoding="utf-8").strip()).resolve()
        for base in (git, common):
            if (base / ref).is_file():
                return f"{(base / ref).read_text(encoding='utf-8').strip()[:7]} ({ref.removeprefix('refs/heads/')})"
        packed = common / "packed-refs"
        if packed.is_file():
            for line in packed.read_text(encoding="utf-8").splitlines():
                if line.endswith(" " + ref):
                    return f"{line[:7]} ({ref.removeprefix('refs/heads/')})"
    except (OSError, IndexError):
        return None
    return None


def get_git_version():
    """Short description of the running app's own git revision (e.g.
    "e69e637" or "e69e637-dirty") — shown in the footer so it's clear which
    deployed code is actually live. Computed once at import time (a running
    process doesn't change git revision under itself). git runs with the working
    tree marked safe, since the web server's user is often not its owner; when git
    cannot run at all, the commit is read from the files of .git
    (read_git_head()). Never raises — no repository just means it isn't shown."""
    try:
        result = subprocess.run(
            ["git", "-c", f"safe.directory={REPO_ROOT}", "describe", "--tags", "--always", "--dirty"],
            cwd=REPO_ROOT, capture_output=True, text=True, timeout=5, check=True)
        if result.stdout.strip():
            return result.stdout.strip()
    except (subprocess.SubprocessError, OSError):
        pass
    return read_git_head(REPO_ROOT)


GIT_VERSION = get_git_version()

# doc/REQUIREMENTS.md R2.5, 2026-09-11: export formats/fields for /export/<fmt>.
EXPORT_FORMATS = {"csv", "json", "xml"}
# `source_categories` are the categories of the source surveys (until 2026-11 the field was
# called "keywords"), `keywords` the keywords of the document (doc/KLICOVA_SLOVA.md)
EXPORT_FIELDS = ["title", "description", "type_name", "source_name",
                 "language", "effective_date", "url", "source_categories", "keywords"]
# A logged-in editor's export is a work list (the "Ke kontrole" filter): it adds
# the designation, the address of the record and the reasons of the review flag.
EDITOR_EXPORT_FIELDS = ["identifier"] + EXPORT_FIELDS + ["record_url", "needs_review", "review_reason"]


def get_db():
    db = getattr(g, '_database', None)
    if db is None:
        db = g._database = pymysql.connect(
            host=os.environ["DB_HOST"], port=int(os.environ["DB_PORT"]),
            user=os.environ["DB_USER"], password=os.environ["DB_PASSWORD"],
            database=os.environ["DB_NAME"], cursorclass=pymysql.cursors.DictCursor,
        )
    return db

@app.teardown_appcontext
def close_connection(exception):
    db = getattr(g, '_database', None)
    if db is not None:
        db.close()


def get_db_last_updated(db):
    """Last modification timestamp across the document catalog —
    `Document.updated_at` is already `ON UPDATE CURRENT_TIMESTAMP` (see
    doc/konsolidace/V01-baseline-schema.sql), so this reflects the most
    recent pipeline rebuild/init_db.py run without any new tracking
    needed. None for a genuinely empty table (a fresh, not-yet-seeded
    database) — never guessed."""
    with db.cursor() as cur:
        cur.execute("SELECT MAX(updated_at) AS last_updated FROM Document")
        row = cur.fetchone()
    return row["last_updated"] if row else None


@app.context_processor
def inject_footer_info():
    """Makes git_version/db_last_updated available to every template
    (the footer lives in base.html, shared by all pages) without every
    route having to remember to pass them explicitly."""
    return {
        "git_version": GIT_VERSION,
        "db_last_updated": get_db_last_updated(get_db()),
        "test_instance": is_test_instance(),
    }


def is_test_instance():
    """doc/NASAZENI.md, odstavec 4.5: the development server nahyc.fd.cvut.cz shows a
    copy of production and says so (`H2DB_INSTANCE=test` in its .env); production
    leaves the variable out."""
    return os.environ.get("H2DB_INSTANCE", "").strip().lower() == "test"

# doc/MPO_PRIPOMINKY.md, krok 2: an English (or other) language variant of an
# act is its own Document linked to the original by TRANSLATION_OF (variant ->
# original, src/tools/language_variants.py). The catalogue shows one row per act:
# the original, with the variants as language links in that row.
TRANSLATION_JOIN = ("LEFT JOIN document_relation tr ON tr.from_document_id = d.id "
                    "AND tr.relation_type = 'TRANSLATION_OF'")
NOT_A_TRANSLATION = ("NOT EXISTS (SELECT 1 FROM document_relation tr WHERE tr.from_document_id = d.id "
                     "AND tr.relation_type = 'TRANSLATION_OF')")

# Optional columns a newer migration adds (src/tools/backfill_eu_act_subtype.py);
# the app keeps working without them until the migration has run on that database.
_present_columns = set()


def has_column(db, table, column):
    """Whether `table.column` exists in the connected database. Only a positive
    answer is cached: after the migration the feature appears without a restart."""
    if (table, column) in _present_columns:
        return True
    with db.cursor() as cur:
        cur.execute("SELECT 1 AS present FROM information_schema.COLUMNS WHERE TABLE_SCHEMA = DATABASE() "
                    "AND TABLE_NAME = %s AND COLUMN_NAME = %s", (table, column))
        found = cur.fetchone() is not None
    if found:
        _present_columns.add((table, column))
    return found


def include_slovak(args=None):
    """The "zahrnout i slovenskou legislativu" switch (doc/MPO_PRIPOMINKY.md,
    odstavec 4.3): Slovak documents are listed only for a logged-in editor
    who turned it on; for everybody else they are left out of the catalogue,
    the search, the exports, the menus and the counts."""
    return catalog_filters.wants_slovak(request.args if args is None else args,
                                        session.get('user_id'))


def review_filter(args=None):
    """The "Ke kontrole" filter key (catalog_filters.REVIEW_FILTERS) of a
    logged-in editor, "" for everybody else and for no or an unknown value."""
    return catalog_filters.wants_review(request.args if args is None else args,
                                        session.get('user_id'))


def pending_visible():
    """Whether documents not public yet ("doplňuje se", publication.py) are shown: to a
    logged-in editor, or when the database has no such column (nothing is pending).
    Outside a request (the query builders called on their own) nothing is hidden."""
    if not has_request_context() or session.get('user_id'):
        return True
    if 'has_pending' not in g:
        with get_db().cursor() as cur:
            g.has_pending = publication.has_column(cur)
    return not g.has_pending


def pending_slugs():
    """Slugs of the documents a visitor must not be led to (not public yet), once per request."""
    if pending_visible():
        return set()
    if 'pending_slugs' not in g:
        with get_db().cursor() as cur:
            cur.execute(f"SELECT slug FROM Document WHERE {publication.COLUMN} = 1")
            g.pending_slugs = {row.get('slug') for row in cur.fetchall()} - {None}
    return g.pending_slugs


def pending_document(slug):
    """Whether the document `slug` is not public yet (for the editor's label)."""
    with get_db().cursor() as cur:
        if not publication.has_column(cur):
            return False
        cur.execute(f"SELECT {publication.COLUMN} AS p FROM Document WHERE slug = %s", (slug,))
        row = cur.fetchone()
    return bool(row and row['p'])


def is_hidden_pending(document):
    """True when a visitor asks for a document that is not public yet (issue #49)."""
    return bool(document) and document.get('slug') in pending_slugs()


def visible_condition(include_sk, alias="d"):
    """(" AND <condition>", params) hiding Slovak documents unless included, and the
    documents not public yet (publication.py) from a visitor."""
    conditions, params = [], []
    if not include_sk:
        condition, params = catalog_filters.public_condition(alias)
        conditions.append(condition)
    if not pending_visible():
        conditions.append(publication.public_condition(alias))
    return "".join(f" AND {c}" for c in conditions), params


def hide_slovak(rows):
    """Drops the rows pointing at a Slovak document (relations, process
    documents) unless the viewer is a logged-in editor: the document page
    itself stays reachable by its address, but is not advertised."""
    if session.get('user_id'):
        return rows
    hidden = pending_slugs()
    return [r for r in rows if not catalog_filters.is_slovak(r)
            and (r.get('other_slug') or r.get('slug')) not in hidden]


def noindex_for(document):
    """True when a page of `document` must tell search engines not to index it:
    a Slovak document (catalog_filters.is_slovak) shown to a visitor who is not
    logged in. The public catalogue does not list such documents
    (doc/MPO_PRIPOMINKY.md, odstavec 4.3), but their pages stay reachable by
    address, and an address can be linked from outside — this is the cheap
    safeguard against a search engine following such a link."""
    return bool(document) and not session.get('user_id') and catalog_filters.is_slovak(document)


NOINDEX = "noindex"


def with_noindex(response, noindex):
    """`response` with `X-Robots-Tag: noindex` when `noindex` (the header covers
    the files a `<meta>` cannot be put into: a PDF, a downloaded page)."""
    if noindex:
        response.headers['X-Robots-Tag'] = NOINDEX
    return response


def vocab(db):
    """The layout of the two vocabularies in the connected database (src/tools/vocabulary.py),
    checked once per request: {'categories': vocabulary.CATEGORIES (SourceCategory) or
    vocabulary.LEGACY_CATEGORIES (Keyword, before migrate_vocabulary.py) or None,
    'terms': 'term' (Term + DocumentTerm), 'legacy' (old DocumentTerm) or None}. The code
    is deployed by `git pull` before the migration runs, so the app serves both."""
    if 'vocab' not in g:
        with db.cursor() as cur:
            tables = vocabulary.table_names(cur)
            g.vocab = {'categories': vocabulary.category_tables(cur, tables),
                       'terms': vocabulary.term_layout(cur, tables)}
    return g.vocab


def apply_vocab(filters, db):
    """Adds to `filters` what the pure query builders need to know about the layout."""
    layout = vocab(db)
    filters['categories'] = layout['categories']
    filters['with_terms'] = layout['terms'] is not None
    filters['legacy_terms'] = layout['terms'] == 'legacy'
    return filters


def areas_enabled(db):
    """True when the database has the areas of the catalogue (data/areas.json,
    src/tools/assign_areas.py, doc/OBLASTI.md): the filter and the tags then show
    them instead of the categories of the source surveys. A database where
    assign_areas.py has not run yet keeps the categories. Checked once per request."""
    if 'areas_enabled' not in g:
        with db.cursor() as cur:
            cur.execute("SELECT COUNT(*) AS c FROM information_schema.TABLES WHERE TABLE_SCHEMA = DATABASE() "
                        "AND TABLE_NAME IN ('Area', 'DocumentArea')")
            enabled = cur.fetchone()['c'] == 2
            if enabled:
                cur.execute("SELECT EXISTS (SELECT 1 FROM DocumentArea) AS e")
                enabled = bool(cur.fetchone()['e'])
        g.areas_enabled = enabled
    return g.areas_enabled


def get_areas(db, include_sk=True):
    """The areas offered in the filter: those of at least one visible document, in
    the order of data/areas.json, as {code, name}."""
    condition, params = visible_condition(include_sk)
    with db.cursor() as cur:
        cur.execute("SELECT a.code, a.name FROM Area a WHERE a.public = 1 AND EXISTS (SELECT 1 FROM DocumentArea da "
                    "JOIN Document d ON d.id = da.document_id WHERE da.area_id = a.id"
                    f"{condition}) ORDER BY a.sort", params)
        return cur.fetchall()


def area_tags(db, doc_ids, include_hidden=False):
    """{document id: [area name]} in the order of data/areas.json. An area that is
    not public ("Oblast dosud neurčena", a worklist of editors, doc/OBLASTI.md) is
    left out unless `include_hidden` (a logged-in editor)."""
    if not doc_ids:
        return {}
    hidden = "" if include_hidden else " AND a.public = 1"
    with db.cursor() as cur:
        cur.execute("SELECT da.document_id, a.name FROM DocumentArea da JOIN Area a ON a.id = da.area_id "
                    f"WHERE da.document_id IN ({', '.join(['%s'] * len(doc_ids))}){hidden} ORDER BY a.sort",
                    list(doc_ids))
        tags = {}
        for row in cur.fetchall():
            tags.setdefault(row['document_id'], []).append(row['name'])
    return tags


def get_filters(include_sk=True):
    """Menu contents. Only sources that are the původce of at least one
    document are offered (doc/MPO_PRIPOMINKY.md, připomínka 1: an empty
    "Evropská centrální banka" used to stay in the menu), grouped by
    data/source_groups.json. Without the Slovak switch only documents that
    are not Slovak count, so the Slovak ministries and ÚNMS SR (STN standards)
    disappear from the menu, and so do the source categories only Slovak
    documents carry ("STN (prijatá v sústave)"); the categories are {id, name}."""
    db = get_db()
    condition, params = visible_condition(include_sk)
    with db.cursor() as cur:
        cur.execute("SELECT id, name FROM DocumentType ORDER BY name")
        types = cur.fetchall()
        cur.execute("SELECT ds.id, ds.name, ds.jurisdiction FROM DocumentSource ds "
                    "WHERE EXISTS (SELECT 1 FROM Document d WHERE d.source_id = ds.id"
                    f"{condition}) ORDER BY ds.name", params)
        sources = cur.fetchall()
        cat = vocab(db)['categories']
        if cat is None:
            categories = []
        else:
            if include_sk:
                cur.execute(f"SELECT id, {cat.name} AS name FROM {cat.table} ORDER BY {cat.name}")
            else:
                cur.execute(f"SELECT c.id, c.{cat.name} AS name FROM {cat.table} c WHERE EXISTS (SELECT 1 "
                            f"FROM {cat.link} dc JOIN Document d ON d.id = dc.document_id WHERE dc.{cat.fk} = c.id"
                            f"{condition}) ORDER BY c.{cat.name}", params)
            categories = cur.fetchall()
    return types, sources, categories


def get_total_document_count(db, include_sk=True):
    """Real count for the hero section's "Search N documents" headline
    (used to be a hardcoded placeholder, "300") — every act regardless of
    lifecycle state, a language variant (TRANSLATION_OF) not counted
    separately, so that it equals the row count of the unfiltered list
    (Slovak documents only with the switch, see include_slovak())."""
    condition, params = visible_condition(include_sk)
    with db.cursor() as cur:
        cur.execute(f"SELECT COUNT(*) AS c FROM Document d WHERE {NOT_A_TRANSLATION}{condition}", params)
        row = cur.fetchone()
    return row["c"] if row else 0


def get_active_document_count(db, include_sk=True):
    """For the hero section's active/inactive breakdown note. "Active"
    means the document's CURRENT version's lifecycle_state is 'active' —
    the same three-way active/superseded/draft distinction DocumentVersion
    already tracks (see src/tools/init_db.py's classify_lifecycle_state()),
    not just every row in Document. The inactive ("outdated") count shown
    alongside it is derived as total - active, not a separate query — so
    the two numbers always add up to the headline total even for the
    (currently nonexistent) edge case of a Document with no current
    version row at all. Language variants are not counted (see
    get_total_document_count())."""
    condition, params = visible_condition(include_sk)
    with db.cursor() as cur:
        cur.execute(f'''
            SELECT COUNT(DISTINCT d.id) AS c FROM Document d
            JOIN DocumentVersion dv ON dv.document_id = d.id
            WHERE dv.is_current = 1 AND dv.lifecycle_state = 'active'
              AND {NOT_A_TRANSLATION}{condition}
        ''', params)
        row = cur.fetchone()
    return row["c"] if row else 0


# Lifecycle states of a document that is not in force YET (doc/MPO_OVERENI_WEBU.md
# Z1: they used to be counted as "historických" on the home page).
UPCOMING_STATES = ('draft', 'promulgated')


def get_upcoming_document_count(db, include_sk=True):
    """Documents whose CURRENT version is a draft or promulgated but not yet
    effective — shown separately from the historical (repealed/superseded)
    ones in the hero note. Same counting rules as get_active_document_count()."""
    condition, params = visible_condition(include_sk)
    placeholders = ', '.join(['%s'] * len(UPCOMING_STATES))
    with db.cursor() as cur:
        cur.execute(f'''
            SELECT COUNT(DISTINCT d.id) AS c FROM Document d
            JOIN DocumentVersion dv ON dv.document_id = d.id
            WHERE dv.is_current = 1 AND dv.lifecycle_state IN ({placeholders})
              AND {NOT_A_TRANSLATION}{condition}
        ''', list(UPCOMING_STATES) + list(params))
        row = cur.fetchone()
    return row["c"] if row else 0

# doc/PLAN.md §16, 2026-09-16: the list was capped at a hardcoded 100
# rows with a static "showing the first 100" banner and no way to reach
# the rest, so ~92 % of the corpus was unreachable through the UI.
PAGE_SIZE = 50

# How many numbered links to show around the current page.
PAGE_WINDOW = 2


def parse_page(args, page_count):
    """1-based page number from the query string, clamped into range.
    Garbage ("?page=abc", "?page=-3", "?page=999") falls back to a valid
    page rather than erroring — a page number is a navigation hint from a
    URL, not input worth rejecting."""
    try:
        page = int(args.get('page', 1))
    except (TypeError, ValueError):
        return 1
    return max(1, min(page, page_count))


def build_page_range(page, page_count):
    """Page numbers to render as links: the first, the last, and a window
    around the current one. `None` marks an elided gap, so the template
    can render an ellipsis without recomputing any of this."""
    if page_count <= 1:
        return []
    wanted = {1, page_count}
    wanted.update(p for p in range(page - PAGE_WINDOW, page + PAGE_WINDOW + 1)
                  if 1 <= p <= page_count)

    out = []
    previous = 0
    for p in sorted(wanted):
        if previous and p > previous + 1:
            out.append(None)
        out.append(p)
        previous = p
    return out


@app.template_global()
def page_url(page):
    """URL for `page` preserving every active filter — the pager must not
    silently drop the search the user is paging through."""
    args = {k: v for k, v in request.args.items() if k != 'page'}
    if page > 1:
        args['page'] = page
    return url_for('index', **args)


# doc/PLAN.md §18, 2026-09-17: `needs_review` was one undifferentiated
# red "Vyžaduje kontrolu" flag for everything detect_data_quality_issues()
# (init_db.py) or the language/EU-gestor backfills ever set it for — 374
# of 1238 documents (30%), but only 8 of those are an actual DEFECT
# (a garbled designation, a fragment title, or an EU act whose Gestor
# couldn't be resolved against EUR-Lex). The other 366 just mean "this
# record is incomplete", which is a different, much less alarming claim.
# These substrings are the only DEFECT-shaped reasons any pipeline stage
# currently produces (src/tools/init_db.py:281-285, backfill_eu_gestor.py's
# UNRESOLVED_REVIEW_REASON) — matched by substring, not equality, because
# the EU-gestor and language reasons carry a dynamic "(...)" suffix.
# The list lives in catalog_filters, which the "Ke kontrole" filter shares.
_DEFECT_REASON_MARKERS = catalog_filters.DEFECT_REASON_MARKERS

REVIEW_SEVERITY = {
    "defect": {"label": "Vyžaduje opravu", "icon": "ph-warning"},
    "approximate": {"label": "Přibližné shrnutí, neověřeno", "icon": "ph-info"},
    "incomplete": {"label": "Neúplné", "icon": "ph-file-dashed"},
}


def classify_review_severity(doc):
    """None if `doc` isn't flagged at all, else which of three severities
    its `needs_review` flag actually means:

    * 'defect' — a real data problem, worth the red warning treatment.
    * 'approximate' — no real description, but `popis_priblizny` carries
      a title-derived summary (doc/PLAN.md §17) — informational, and
      already labelled inline where the summary itself is shown.
    * 'incomplete' — nothing else applies (typically just a missing
      description, or an auto-detected language worth double-checking).

    Takes a plain dict/row (works for both a DB row and a test double) —
    reads `needs_review`, `review_reason`, `popis_priblizny`,
    `description`, nothing else."""
    if not doc.get('needs_review'):
        return None
    reason = doc.get('review_reason') or ''
    if any(marker in reason for marker in _DEFECT_REASON_MARKERS):
        return 'defect'
    has_approximate_summary = (bool((doc.get('popis_priblizny') or '').strip())
                               and not (doc.get('description') or '').strip())
    return 'approximate' if has_approximate_summary else 'incomplete'


@app.template_global()
def review_badge(doc):
    """{'severity', 'label', 'icon'} for `doc`, or None when it isn't
    flagged — the single call a template needs to render the right badge."""
    severity = classify_review_severity(doc)
    if severity is None:
        return None
    return {'severity': severity, **REVIEW_SEVERITY[severity]}


def parse_filters(args, include_sk=False, review=""):
    """doc/REQUIREMENTS.md R2.3/R2.5, 2026-09-11: extracts the recognized
    search/filter query params into a plain dict, shared by index() and
    /export/<fmt> so both apply identical filtering.

    doc/MPO_PRIPOMINKY.md, krok 2: `type_id` may also name an EU act subtype
    ("podtyp-delegated"), `jurisdikce` selects a jurisdiction (empty = the
    default, catalog_filters.DEFAULT_JURISDICTION), and the synonym entries
    the query triggers (data/search_synonyms.json) are resolved here.
    `include_sk` is the Slovak switch (include_slovak()); without it Slovak
    documents are filtered out and "Slovensko" is not a valid jurisdiction.
    `review` is the editors' "Ke kontrole" filter (review_filter()); the
    caller resolves it, so a visitor's parameter never gets here."""
    q = args.get('q', '').strip()
    type_id, eu_subtype = catalog_filters.split_type_filter(args.get('type_id', ''))
    return {
        'q': q,
        'type_id': type_id,
        'eu_subtype': eu_subtype,
        'source_id': args.get('source_id', ''),
        # the category of the source surveys; `keyword_id` is its name in links made before 2026-11
        'category_id': args.get('category_id', '') or args.get('keyword_id', ''),
        'oblast': args.get('oblast', '').strip(),
        'jurisdiction': catalog_filters.resolve_jurisdiction(args.get('jurisdikce', ''),
                                                             include_slovak=include_sk),
        'include_sk': include_sk,
        'review': review,
        'synonyms': catalog_filters.match_synonyms(q, catalog_filters.load_synonyms()) if q else [],
    }


def build_filter_clause(filters):
    """The shared WHERE fragment + params behind both the document list
    and its result count — kept in one place so the two can never drift
    apart and report different totals. Conditions are on the document `d`
    itself; in the grouped list (one row per act) they decide which acts
    match through any of their language variants."""
    clause = ""
    params = []

    if filters['q']:
        like = f"%{filters['q']}%"
        conditions = ["d.title LIKE %s", "d.description LIKE %s", "d.identifier LIKE %s"]
        params.extend([like, like, like])
        terms, identifiers = catalog_filters.expansion(filters.get('synonyms') or [])
        for term in terms:
            conditions += ["d.title LIKE %s", "d.description LIKE %s"]
            params.extend([f"%{term}%", f"%{term}%"])
        if identifiers:
            conditions.append(f"d.identifier IN ({', '.join(['%s'] * len(identifiers))})")
            params.extend(identifiers)
        if filters.get('with_terms'):
            # doc/KLICOVA_SLOVA.md: the keywords of the document (EuroVoc, ICS, ČAS, model)
            term_likes = [like] + [f"%{term}%" for term in terms]
            matches = " OR ".join(["t.term LIKE %s"] * len(term_likes))
            if filters.get('legacy_terms'):  # before src/tools/migrate_vocabulary.py
                conditions.append(f"EXISTS (SELECT 1 FROM DocumentTerm t WHERE t.document_id = d.id AND ({matches}))")
            else:
                conditions.append("EXISTS (SELECT 1 FROM DocumentTerm dtm JOIN Term t ON t.id = dtm.term_id "
                                  f"WHERE dtm.document_id = d.id AND ({matches}))")
            params.extend(term_likes)
        # the categories of the source surveys stay searchable, though no longer shown (doc/OBLASTI.md)
        cat = filters.get('categories', vocabulary.CATEGORIES)
        if cat is not None:
            conditions.append(f"EXISTS (SELECT 1 FROM {cat.link} sk JOIN {cat.table} sw ON sw.id = sk.{cat.fk} "
                              f"WHERE sk.document_id = d.id AND sw.{cat.name} LIKE %s)")
            params.append(like)
        clause += " AND (" + " OR ".join(conditions) + ")"

    if filters['type_id']:
        clause += " AND d.type_id = %s"
        params.append(filters['type_id'])

    if filters.get('eu_subtype'):
        clause += " AND d.eu_act_subtype = %s"
        params.append(filters['eu_subtype'])

    if filters['source_id']:
        clause += " AND d.source_id = %s"
        params.append(filters['source_id'])

    cat = filters.get('categories', vocabulary.CATEGORIES)
    if filters.get('category_id') and cat is not None:
        clause += (f" AND EXISTS (SELECT 1 FROM {cat.link} fc WHERE fc.document_id = d.id "
                   f"AND fc.{cat.fk} = %s)")
        params.append(filters['category_id'])

    if filters.get('oblast'):
        clause += (" AND EXISTS (SELECT 1 FROM DocumentArea fa JOIN Area fx ON fx.id = fa.area_id "
                   "WHERE fa.document_id = d.id AND fx.code = %s)")
        params.append(filters['oblast'])

    condition, condition_params = catalog_filters.jurisdiction_condition(
        filters.get('jurisdiction') or 'vse')
    if condition:
        clause += f" AND {condition}"
        params.extend(condition_params)

    condition, condition_params = catalog_filters.review_condition(filters.get('review') or '')
    if condition:
        clause += f" AND {condition}"
        params.extend(condition_params)

    # doc/MPO_PRIPOMINKY.md, odstavec 4.3: Slovak documents only with the
    # switch; a filters dict without the key is the public view.
    condition, condition_params = visible_condition(filters.get('include_sk', False))
    clause += condition
    params.extend(condition_params)

    return clause, params


def build_matching_acts_query(filters):
    """Ids of the ACTS (originals) any language variant of which matches
    `filters` — the subquery behind the grouped list and its count."""
    clause, params = build_filter_clause(filters)
    return f'''
        SELECT DISTINCT COALESCE(tr.to_document_id, d.id) AS act_id
        FROM Document d
        {TRANSLATION_JOIN}
        LEFT JOIN DocumentType dt ON d.type_id = dt.id
        LEFT JOIN DocumentSource ds ON d.source_id = ds.id
        WHERE 1=1{clause}
    ''', params


def build_count_query(filters, group_variants=False):
    """doc/PLAN.md §16, 2026-09-16: total number of documents matching
    `filters`, for the pager.

    COUNT(DISTINCT d.id), not COUNT(*): the keyword filter used to join
    the keyword (now source category) links, which multiplied a document's
    rows by its keyword count (3231 links over 1238 documents) and
    paginated into empty pages — the same trap R2.1 exists for, and that
    commit ebc1f60 had to fix once already with GROUP BY d.id. The filter
    is an EXISTS now; the DISTINCT stays as a guard.

    group_variants=True (the catalogue): the number of acts, i.e. of rows
    of the grouped list (doc/MPO_PRIPOMINKY.md, krok 2)."""
    if group_variants:
        acts, params = build_matching_acts_query(filters)
        return f"SELECT COUNT(*) AS c FROM ({acts}) acts", params
    clause, params = build_filter_clause(filters)
    return f'''
        SELECT COUNT(DISTINCT d.id) AS c
        FROM Document d
        LEFT JOIN DocumentType dt ON d.type_id = dt.id
        LEFT JOIN DocumentSource ds ON d.source_id = ds.id
        WHERE 1=1{clause}
    ''', params


DOCUMENT_COLUMNS = '''d.id, d.slug, d.identifier, d.title, d.description, d.popis_priblizny,
               dt.name as type_name,
               ds.name as source_name, d.language, d.effective_date, d.url,
               d.file_path, dt.restricted_fulltext, d.needs_review, d.review_reason'''


def build_document_query(filters, limit=None, offset=None, group_variants=False, with_subtype=False):
    """doc/REQUIREMENTS.md R2.1/R2.3/R2.5, 2026-09-11: pure function (no
    DB access) building the parameterized SQL + params for the filtered
    document list. Shared by index() (one page at a time, see PAGE_SIZE)
    and /export/<fmt> (limit=None, i.e. the full filtered result set — an
    export must not silently truncate at the UI's page size). Returns
    (sql, params).

    group_variants=True (the catalogue, doc/MPO_PRIPOMINKY.md krok 2): one
    row per act — the original of every language-variant group that has a
    matching member. The export keeps one record per document, since each
    language version has its own title and URL. with_subtype adds
    Document.eu_act_subtype (only once that column exists)."""
    columns = DOCUMENT_COLUMNS + (", d.eu_act_subtype" if with_subtype else ", NULL AS eu_act_subtype")
    if group_variants:
        acts, params = build_matching_acts_query(filters)
        base_query = f'''
        SELECT {columns}
        FROM Document d
        LEFT JOIN DocumentType dt ON d.type_id = dt.id
        LEFT JOIN DocumentSource ds ON d.source_id = ds.id
        WHERE d.id IN ({acts})
        ORDER BY d.title ASC'''
    else:
        base_query = f'''
        SELECT {columns}
        FROM Document d
        LEFT JOIN DocumentType dt ON d.type_id = dt.id
        LEFT JOIN DocumentSource ds ON d.source_id = ds.id
        WHERE 1=1
    '''
        clause, params = build_filter_clause(filters)
        base_query += clause
        base_query += " GROUP BY d.id ORDER BY d.title ASC"

    if limit is not None:
        base_query += " LIMIT %s"
        params.append(limit)
        if offset:
            base_query += " OFFSET %s"
            params.append(offset)

    return base_query, params


def fetch_documents_with_tags(db, filters, limit=None, offset=None, group_variants=False,
                              with_subtype=False):
    """Runs build_document_query() and attaches each document's source
    categories as tags, exactly like index()'s original inline logic. Returns
    (documents, doc_tags) — used by both index() and /export/<fmt>."""
    query, params = build_document_query(filters, limit=limit, offset=offset,
                                         group_variants=group_variants, with_subtype=with_subtype)
    with db.cursor() as cur:
        cur.execute(query, params)
        documents = cur.fetchall()

        doc_ids = [doc['id'] for doc in documents]
        doc_tags = {}
        cat = filters.get('categories', vocabulary.CATEGORIES)
        if doc_ids and cat is not None:
            placeholders = ','.join(['%s'] * len(doc_ids))
            cur.execute(f"SELECT dc.document_id, c.{cat.name} AS name FROM {cat.table} c "
                        f"JOIN {cat.link} dc ON c.id = dc.{cat.fk} WHERE dc.document_id IN ({placeholders})", doc_ids)
            for tag in cur.fetchall():
                doc_tags.setdefault(tag['document_id'], []).append(tag['name'])
    return documents, doc_tags


def fetch_document_terms(db, doc_ids):
    """{document id: [keyword]} — the keywords of the documents (doc/KLICOVA_SLOVA.md) in
    the order of TERM_ORIGINS and of their source; {} without keywords in the database."""
    layout = vocab(db)['terms']
    if not doc_ids or layout is None:
        return {}
    placeholders = ','.join(['%s'] * len(doc_ids))
    if layout == 'legacy':
        query = (f"SELECT t.document_id, t.origin, t.term FROM DocumentTerm t WHERE t.document_id IN ({placeholders}) "
                 "ORDER BY t.document_id, t.position, t.term")
    else:
        query = ("SELECT l.document_id, t.origin, t.term FROM DocumentTerm l JOIN Term t ON t.id = l.term_id "
                 f"WHERE l.document_id IN ({placeholders}) ORDER BY l.document_id, l.position, t.term")
    order = {origin: i for i, (origin, _, _) in enumerate(TERM_ORIGINS)}
    with db.cursor() as cur:
        cur.execute(query, list(doc_ids))
        rows = cur.fetchall()
    terms = {}
    for row in sorted(rows, key=lambda r: order.get(r['origin'], len(order))):
        terms.setdefault(row['document_id'], []).append(row['term'])
    return terms


def attach_language_variants(db, documents, include_sk=True):
    """Sets doc['variants'] on every act that has language variants: a list of
    {'language', 'slug', 'is_self'} — the act itself first, then its
    translations by language. Acts without variants get an empty list."""
    for doc in documents:
        doc['variants'] = []
    if not documents:
        return
    by_id = {doc['id']: doc for doc in documents}
    placeholders = ','.join(['%s'] * len(by_id))
    condition, params = visible_condition(include_sk, alias="o")
    with db.cursor() as cur:
        cur.execute(f'''
            SELECT r.to_document_id AS act_id, o.slug, o.language
            FROM document_relation r JOIN Document o ON o.id = r.from_document_id
            WHERE r.relation_type = 'TRANSLATION_OF' AND r.to_document_id IN ({placeholders}){condition}
            ORDER BY o.language, o.id
        ''', list(by_id) + params)
        rows = cur.fetchall()
    for row in rows:
        doc = by_id[row['act_id']]
        if not doc['variants']:
            doc['variants'].append({'language': doc['language'] or '?', 'slug': doc['slug'], 'is_self': True})
        doc['variants'].append({'language': row['language'] or '?', 'slug': row['slug'], 'is_self': False})


def type_menu(types, with_subtype):
    """The type menu: the document types, then (once Document.eu_act_subtype
    exists) the EU act subtypes as "podtyp-<value>"."""
    subtypes = ([{'id': catalog_filters.SUBTYPE_PREFIX + key, 'name': label}
                 for key, label in catalog_filters.EU_SUBTYPES.items()] if with_subtype else [])
    return types, subtypes


def review_menu(db, filters):
    """[(value, label, count)] for the editors' "Ke kontrole" menu: each
    choice with the number of rows (acts) it would list together with the
    other active filters; None for "Bez omezení" (that is the result count
    of the page itself without the filter, not worth a query)."""
    options = []
    with db.cursor() as cur:
        for value, label in catalog_filters.review_options():
            if not value:
                options.append((value, label, None))
                continue
            query, params = build_count_query({**filters, 'review': value}, group_variants=True)
            cur.execute(query, params)
            row = cur.fetchone()
            options.append((value, label, row['c'] if row else 0))
    return options


@app.route('/')
def index():
    db = get_db()
    include_sk = include_slovak()
    if 'keyword_id' in request.args:  # a link from before the source categories were renamed
        args = request.args.to_dict(flat=False)
        keyword_id = args.pop('keyword_id')
        args.setdefault('category_id', keyword_id)
        return redirect(url_for('index', **args), code=301)
    review = review_filter()
    filters = apply_vocab(parse_filters(request.args, include_sk=include_sk, review=review), db)
    with_subtype = has_column(db, 'Document', 'eu_act_subtype')
    if not with_subtype:
        filters['eu_subtype'] = ''
    types, sources, categories = get_filters(include_sk)
    db_areas = areas_enabled(get_db())
    areas = get_areas(get_db(), include_sk) if db_areas else []
    types, subtypes = type_menu(types, with_subtype)
    source_groups = catalog_filters.group_sources(sources, catalog_filters.load_source_groups())

    with db.cursor() as cur:
        count_query, count_params = build_count_query(filters, group_variants=True)
        cur.execute(count_query, count_params)
        row = cur.fetchone()
    result_count = row['c'] if row else 0
    review_options = review_menu(db, filters) if session.get('user_id') else []

    page_count = max(1, math.ceil(result_count / PAGE_SIZE))
    page = parse_page(request.args, page_count)

    documents, doc_tags = fetch_documents_with_tags(
        db, filters, limit=PAGE_SIZE, offset=(page - 1) * PAGE_SIZE,
        group_variants=True, with_subtype=with_subtype)
    attach_language_variants(db, documents, include_sk)
    # Set here, not in fetch_documents_with_tags(): /export/<fmt> shares
    # that helper and must not pick up a key it was never meant to emit.
    for doc in documents:
        doc['has_local_copy'] = (not doc['restricted_fulltext']
                                 and local_copy_path(doc['file_path']) is not None)
        doc['has_clean_text'] = (not doc['restricted_fulltext']
                                 and clean_text_path(doc['file_path']) is not None)
        doc['eu_subtype_label'] = catalog_filters.EU_SUBTYPES.get(doc.get('eu_act_subtype') or '')
    if db_areas:  # the tags of the list are the areas, not the source categories
        doc_tags = area_tags(db, [doc['id'] for doc in documents], include_hidden=bool(session.get('user_id')))
    total_document_count = get_total_document_count(db, include_sk)
    active_document_count = get_active_document_count(db, include_sk)
    upcoming_document_count = get_upcoming_document_count(db, include_sk)
    inactive_document_count = total_document_count - active_document_count - upcoming_document_count

    selected_type = request.args.get('type_id', '')
    return render_template('index.html',
                           documents=documents,
                           doc_tags=doc_tags,
                           types=types,
                           subtypes=subtypes,
                           selected_type=selected_type,
                           source_groups=source_groups,
                           jurisdiction_options=catalog_filters.jurisdiction_options(
                               include_slovak=include_sk),
                           selected_jurisdiction=request.args.get('jurisdikce', ''),
                           logged_in=bool(session.get('user_id')),
                           include_sk=include_sk,
                           review_options=review_options,
                           selected_review=review,
                           synonyms=filters['synonyms'],
                           categories=categories,
                           areas=areas,
                           areas_mode=db_areas,
                           total_document_count=total_document_count,
                           active_document_count=active_document_count,
                           upcoming_document_count=upcoming_document_count,
                           inactive_document_count=inactive_document_count,
                           result_count=result_count,
                           page=page,
                           page_count=page_count,
                           page_size=PAGE_SIZE,
                           page_range=build_page_range(page, page_count),
                           request=request)

def fetch_document_detail(db, slug):
    """Everything the per-document page shows, or None when no document
    carries that slug. Three of these tables are populated but were never
    surfaced anywhere in the UI before doc/PLAN.md §16: DocumentVersion
    (1258 rows, until now read only for the hero's aggregate count),
    document_relation (46 edges) and the record's own jurisdiction
    columns."""
    with db.cursor() as cur:
        cur.execute('''
            SELECT d.id, d.slug, d.identifier, d.title, d.description,
                   d.popis_priblizny,
                   d.language, d.effective_date, d.url, d.file_path,
                   d.jurisdikce, d.jurisdikce_uroven, d.needs_review,
                   d.review_reason, d.updated_at,
                   dt.name AS type_name, dt.restricted_fulltext,
                   ds.name AS source_name
            FROM Document d
            LEFT JOIN DocumentType dt ON d.type_id = dt.id
            LEFT JOIN DocumentSource ds ON d.source_id = ds.id
            WHERE d.slug = %s
        ''', (slug,))
        document = cur.fetchone()
        if document is None:
            return None

        # doc/MPO_PRIPOMINKY.md krok 3: when and by what the state was last checked
        # (src/tools/status_checks.py); a database without the two columns yet shows none.
        try:
            cur.execute('SELECT status_checked_at, status_checked_by FROM Document WHERE id = %s',
                        (document['id'],))
            document.update(cur.fetchone())
        except pymysql.err.OperationalError as error:
            if error.args[0] != 1054:  # unknown column
                raise
            document.update(status_checked_at=None, status_checked_by=None)

        # issue #37: where the description of a legal act comes from ("§ 1 Předmět úpravy, doslova
        # z textu předpisu"); a database without the column yet shows none
        document['popis_zdroj'] = None
        if has_column(db, 'Document', 'popis_zdroj'):
            cur.execute('SELECT popis_zdroj FROM Document WHERE id = %s', (document['id'],))
            document['popis_zdroj'] = cur.fetchone()['popis_zdroj']

        cat = vocab(db)['categories']
        tags = []  # the tags of the page: the source categories, or the areas once there are some
        if cat is not None:
            cur.execute(f"SELECT c.{cat.name} AS name FROM {cat.table} c JOIN {cat.link} dc ON c.id = dc.{cat.fk} "
                        f"WHERE dc.document_id = %s ORDER BY c.{cat.name}", (document['id'],))
            tags = [r['name'] for r in cur.fetchall()]
        terms = fetch_terms(db, cur, document['id'])
        if areas_enabled(db):  # the page shows the areas; the source categories stay hidden (doc/OBLASTI.md)
            tags = area_tags(db, [document['id']], include_hidden=bool(session.get('user_id'))).get(
                document['id'], [])

        versions = fetch_versions(cur, document['id'])

        # Both directions in one pass: `direction` tells the template
        # whether this document is the subject or the object of the
        # relation, so e.g. an IMPLEMENTS edge can be phrased correctly
        # from either end rather than always reading as if this record
        # were the implementing one.
        cur.execute('''
            SELECT r.relation_type, 'from' AS direction, r.note,
                   o.id AS other_id, o.slug AS other_slug,
                   o.title AS other_title, o.identifier AS other_identifier,
                   o.identifier AS identifier, o.jurisdikce AS jurisdikce,
                   o.language AS other_language, ot.name AS other_type,
                   (SELECT ov.lifecycle_state FROM DocumentVersion ov
                    WHERE ov.document_id = o.id AND ov.is_current = 1 LIMIT 1) AS other_state
            FROM document_relation r
            JOIN Document o ON o.id = r.to_document_id
            LEFT JOIN DocumentType ot ON ot.id = o.type_id
            WHERE r.from_document_id = %s
            UNION ALL
            SELECT r.relation_type, 'to' AS direction, r.note,
                   o.id AS other_id, o.slug AS other_slug,
                   o.title AS other_title, o.identifier AS other_identifier,
                   o.identifier AS identifier, o.jurisdikce AS jurisdikce,
                   o.language AS other_language, ot.name AS other_type,
                   (SELECT ov.lifecycle_state FROM DocumentVersion ov
                    WHERE ov.document_id = o.id AND ov.is_current = 1 LIMIT 1) AS other_state
            FROM document_relation r
            JOIN Document o ON o.id = r.from_document_id
            LEFT JOIN DocumentType ot ON ot.id = o.type_id
            WHERE r.to_document_id = %s
        ''', (document['id'], document['id']))
        # doc/MPO_PRIPOMINKY.md, odstavec 4.3: a visitor is not led to a
        # Slovak document (NATIONAL_EQUIVALENT, a Slovak language variant).
        relations = hide_slovak(cur.fetchall())

        # doc/PLAN.md §20, 2026-09-17: the reciprocal of node_document —
        # which V02 process nodes cite this document, and how (LEGAL_BASIS
        # vs SOURCE). This is what demonstrates layer C actually works
        # both ways: /proces/<id> links to its documents, this links back.
        cur.execute('''
            SELECT pn.id AS node_id, pn.name AS node_name, nd.link_type
            FROM node_document nd JOIN process_node pn ON pn.id = nd.node_id
            WHERE nd.document_id = %s ORDER BY pn.id, nd.link_type
        ''', (document['id'],))
        process_nodes = cur.fetchall()

    return {"document": document, "tags": tags, "terms": terms,
            "versions": versions, "relations": relations,
            "process_nodes": process_nodes}


TERM_ORIGINS = [
    ("eurovoc", "Deskriptory EuroVoc", "Úřední indexace Úřadu pro publikace EU (Cellar)."),
    ("cas", "Deskriptory ČSN", "Klíčová slova české normy v katalogu ČAS."),
    ("ics", "Třídník ICS", "Mezinárodní třídění norem, podle českého převzetí v katalogu ČAS."),
    ("model", "Odvozená klíčová slova", "Odvodil jazykový model z názvu, anotace a textu dokumentu; neověřeno."),
]


def fetch_terms(db, cur, document_id):
    """doc/KLICOVA_SLOVA.md: the keywords of a document by origin, in the order of
    TERM_ORIGINS — [{"origin", "label", "note", "terms": [{"term", "term_en", "code"}]}];
    a database without keywords yet gives none. Reads Term + DocumentTerm, or the old
    DocumentTerm before src/tools/migrate_vocabulary.py."""
    layout = vocab(db)['terms']
    if layout is None:
        return []
    if layout == 'legacy':
        cur.execute('SELECT origin, code, term, term_en FROM DocumentTerm WHERE document_id = %s '
                    'ORDER BY origin, position, term', (document_id,))
    else:
        cur.execute('SELECT t.origin, t.code, t.term, t.term_en FROM DocumentTerm l JOIN Term t ON t.id = l.term_id '
                    'WHERE l.document_id = %s ORDER BY t.origin, l.position, t.term', (document_id,))
    by_origin = {}
    for row in cur.fetchall():
        by_origin.setdefault(row['origin'], []).append(row)
    return [{"origin": origin, "label": label, "note": note, "terms": by_origin[origin]}
            for origin, label, note in TERM_ORIGINS if origin in by_origin]


def fetch_versions(cur, document_id):
    """The versions of a document, oldest first. `url` (the version's page at its
    publisher, e.g. a consolidated version in EUR-Lex; src/tools/eu_consolidations.py)
    is None in a database without that column yet."""
    try:
        cur.execute('''
            SELECT version, edition_label, effective_date, is_current, lifecycle_state, file_path, url
            FROM DocumentVersion WHERE document_id = %s ORDER BY version
        ''', (document_id,))
    except pymysql.err.OperationalError as error:
        if error.args[0] != 1054:  # unknown column
            raise
        cur.execute('''
            SELECT version, edition_label, effective_date, is_current, lifecycle_state, file_path, NULL AS url
            FROM DocumentVersion WHERE document_id = %s ORDER BY version
        ''', (document_id,))
    return cur.fetchall()


VERSION_PUBLISHERS = (("e-sbirka.gov.cz", "e-Sbírka"), ("eur-lex.europa.eu", "EUR-Lex"))


def version_link_label(url):
    """The publisher a version's page belongs to ("e-Sbírka", "EUR-Lex"), else "zdroj"."""
    return next((label for host, label in VERSION_PUBLISHERS if host in (url or "")), "zdroj")


def czech_iso_date(value):
    """"2025-08-01" -> "01.08.2025" (dd.mm.yyyy, the project's date format); any other
    text is returned as it is."""
    text = str(value or "")
    if len(text) == 10 and text[4] == "-" and text[7] == "-" and text.replace("-", "").isdigit():
        year, month, day = text.split("-")
        return f"{int(day):02d}.{int(month):02d}.{year}"
    return text


def annotate_versions(document, versions):
    """Marks the version whose text the document shows (`is_shown`: its file is the
    document's `file_path`) and the versions with a readable text of their own
    (`has_text`); returns the shown version or None. A restricted type (paid
    standards) never offers a text."""
    shown = None
    # a long history (consolidated versions of an EU act) shows the older superseded
    # versions folded; the first (original) version stays in view
    fold = len(versions) > 8
    for i, v in enumerate(versions):
        v['link_label'] = version_link_label(v.get('url'))
        v['effective_label'] = czech_iso_date(v.get('effective_date'))
        v['is_folded'] = fold and i > 0 and v['lifecycle_state'] == 'superseded' and not v['is_current']
        v['has_text'] = (not document['restricted_fulltext']
                         and clean_text_path(v.get('file_path')) is not None)
        v['is_shown'] = bool(v.get('file_path')) and v.get('file_path') == document['file_path']
        if v['is_shown'] and (shown is None or v['is_current']):
            shown = v
    if shown is not None:
        shown['is_folded'] = False
    return shown


@app.route('/dokument/<slug>')
def document_detail(slug):
    """doc/PLAN.md §16, 2026-09-16: permanent page for one document.

    Keyed on `Document.slug`, never on `Document.id` — init_db.py
    TRUNCATEs and reloads on every rebuild, so ids are reassigned and any
    link built on one silently rots (§14 caught exactly that happening to
    id 147). See src/tools/slug.py."""
    detail = fetch_document_detail(get_db(), slug)
    if detail is None or is_hidden_pending(detail['document']):
        abort(404)
    document = detail['document']
    # issue #49: a new document an editor sees before it is complete and public
    detail['is_pending'] = bool(session.get('user_id')) and pending_document(slug)
    # The page of a Slovak document stays reachable by its address (it is
    # not secret), only it is not listed; say so instead of pretending.
    detail['is_slovak'] = catalog_filters.is_slovak(document)
    detail['has_local_copy'] = (not document['restricted_fulltext']
                                and local_copy_path(document['file_path']) is not None)
    detail['has_clean_text'] = (not document['restricted_fulltext']
                                and clean_text_path(document['file_path']) is not None)
    detail['shown_version'] = annotate_versions(document, detail['versions'])
    noindex = noindex_for(document)
    return with_noindex(make_response(render_template('document.html', noindex=noindex, **detail)), noindex)


def local_copy_path(file_path):
    """Path of the downloaded original for a Document.file_path, or None when
    it is not on this machine. `file_path` is recorded in the database by the
    pipeline, but the files themselves (data/fulltext/, gitignored, large)
    exist only where they were downloaded — so a link to one must be offered
    only when the file is really there, not whenever the column is set.
    Verified to stay inside FULLTEXT_DIR (defence in depth, as for any path
    that ends up in send_file)."""
    if not file_path:
        return None
    full_path = (REPO_ROOT / file_path).resolve()
    if FULLTEXT_DIR not in full_path.parents or not full_path.is_file():
        return None
    return full_path


def clean_text_path(file_path):
    """Path of the extracted clean text for a Document.file_path (a raw
    `data/fulltext/...` download), or None when there is none — only HTML
    downloads from the supported sources are ever extracted
    (src/tools/extract_fulltext.py), and only after `--apply`; a PDF's text is
    made from the HTML of the same EUR-Lex document and stored under the PDF's
    name. Verified to
    stay inside CLEAN_TEXT_DIR, like /fulltext/<id> does for FULLTEXT_DIR."""
    if not file_path:
        return None
    try:
        relative = (REPO_ROOT / file_path).resolve().relative_to(FULLTEXT_DIR)
    except ValueError:
        return None
    if relative.suffix.lower() not in ('.html', '.pdf'):
        return None
    candidate = (CLEAN_TEXT_DIR / relative).with_suffix('.html').resolve()
    if CLEAN_TEXT_DIR not in candidate.parents or not candidate.is_file():
        return None
    return candidate


@app.route('/dokument/<slug>/text')
def document_text(slug):
    """GitHub issue #2: the document's text rendered inside the application
    (own styling, no foreign scripts) instead of the raw downloaded page.
    The same access rule as /fulltext/<id>: a restricted DocumentType (paid
    or copyrighted standards) is refused server-side regardless of which
    link the visitor followed. The HTML comes only from
    src/tools/extract_fulltext.py's closed vocabulary (no links, scripts or
    attributes), which is why the template may output it unescaped."""
    with get_db().cursor() as cur:
        cur.execute('''
            SELECT d.id, d.slug, d.identifier, d.title, d.url, d.file_path, d.jurisdikce,
                   dt.restricted_fulltext
            FROM Document d
            LEFT JOIN DocumentType dt ON d.type_id = dt.id
            WHERE d.slug = %s
        ''', (slug,))
        document = cur.fetchone()
        versions = fetch_versions(cur, document['id']) if document and document.get('id') else []
    if document is None or is_hidden_pending(document):
        abort(404)
    if document['restricted_fulltext']:
        abort(403)
    path = clean_text_path(document['file_path'])
    if path is None:
        abort(404)
    # which version the text is (a consolidated version of an EU act), when the versions say so
    shown = annotate_versions(document, versions)
    noindex = noindex_for(document)
    return with_noindex(make_response(render_template('fulltext.html', document=document, noindex=noindex,
                                                      version=shown if shown and shown.get('url') else None,
                                                      text_html=path.read_text(encoding='utf-8'))), noindex)


@app.route('/dokument/<slug>/verze/<int:version>/text')
def version_text(slug, version):
    """The readable text of one version of a document (e.g. the original text of an
    EU act whose page shows its consolidated version; src/tools/eu_consolidations.py).
    The same access rules as /dokument/<slug>/text."""
    with get_db().cursor() as cur:
        cur.execute('''
            SELECT d.id, d.slug, d.identifier, d.title, d.url, d.file_path, d.jurisdikce,
                   dt.restricted_fulltext
            FROM Document d
            LEFT JOIN DocumentType dt ON d.type_id = dt.id
            WHERE d.slug = %s
        ''', (slug,))
        document = cur.fetchone()
        if document is None or is_hidden_pending(document):
            abort(404)
        versions = fetch_versions(cur, document['id'])
    if document['restricted_fulltext']:
        abort(403)
    chosen = next((v for v in versions if v['version'] == version), None)
    path = clean_text_path(chosen['file_path']) if chosen else None
    if path is None:
        abort(404)
    chosen['link_label'] = version_link_label(chosen.get('url'))
    noindex = noindex_for(document)
    return with_noindex(make_response(render_template('fulltext.html', document=document, noindex=noindex,
                                                      version=chosen,
                                                      text_html=path.read_text(encoding='utf-8'))), noindex)


def fetch_process_overview(db):
    """Everything `/procesy` shows: the 7 process nodes, the 4×7
    `node_variability` matrix (installation type × node), and the
    `node_edge` graph — doc/PLAN.md §16/§20's layer-C gap: this data has
    existed since Step 3a but was never referenced by `app/app.py` at
    all before now."""
    with db.cursor() as cur:
        cur.execute('''
            SELECT pn.id, pn.name, pn.chapter_ref, pc.name AS process_class_name
            FROM process_node pn
            JOIN process_class pc ON pc.id = pn.process_class_id
            ORDER BY pn.id
        ''')
        nodes = cur.fetchall()

        cur.execute('SELECT code, name FROM installation_type ORDER BY id')
        installation_types = cur.fetchall()

        cur.execute('''
            SELECT nv.node_id, it.code AS installation_type_code,
                   il.label AS intensity_label, nv.specifics
            FROM node_variability nv
            JOIN installation_type it ON it.id = nv.installation_type_id
            JOIN intensity_level il ON il.code = nv.intensity_code
        ''')
        variability_matrix = {}
        for row in cur.fetchall():
            variability_matrix.setdefault(row['node_id'], {})[row['installation_type_code']] = row

        cur.execute('''
            SELECT from_node_id, to_node_id, direction, `character`, description
            FROM node_edge ORDER BY from_node_id, to_node_id
        ''')
        edges = cur.fetchall()

    return {"nodes": nodes, "installation_types": installation_types,
            "variability_matrix": variability_matrix, "edges": edges}


def fetch_node_detail(db, node_id):
    """Everything `/proces/<node_id>` shows, or None when no node carries
    that id. Mirrors `fetch_document_detail()`'s shape: one function, one
    cursor, sequential queries, a plain dict `render_template` splats."""
    with db.cursor() as cur:
        cur.execute('''
            SELECT pn.id, pn.name, pn.chapter_ref, pc.name AS process_class_name
            FROM process_node pn
            JOIN process_class pc ON pc.id = pn.process_class_id
            WHERE pn.id = %s
        ''', (node_id,))
        node = cur.fetchone()
        if node is None:
            return None

        cur.execute('''
            SELECT purpose, role_in_phase, trigger_condition, key_decision_point,
                   v01_link_description
            FROM node_description WHERE node_id = %s
        ''', (node_id,))
        description = cur.fetchone()

        cur.execute('''
            SELECT id, branch_code, branch_name, activation_condition, description,
                   output_document, is_default
            FROM node_branch WHERE node_id = %s ORDER BY is_default DESC, branch_code
        ''', (node_id,))
        branches = cur.fetchall()
        branch_ids = [b['id'] for b in branches]
        steps_by_branch = {}
        if branch_ids:
            placeholders = ','.join(['%s'] * len(branch_ids))
            cur.execute(f'''
                SELECT branch_id, step_number, title, description
                FROM branch_step WHERE branch_id IN ({placeholders})
                ORDER BY branch_id, step_number
            ''', branch_ids)
            for row in cur.fetchall():
                steps_by_branch.setdefault(row['branch_id'], []).append(row)
        for branch in branches:
            branch['steps'] = steps_by_branch.get(branch['id'], [])

        cur.execute('''
            SELECT seq_no, description, is_specific_to_hydrogen
            FROM node_input WHERE node_id = %s ORDER BY seq_no
        ''', (node_id,))
        inputs = cur.fetchall()

        cur.execute('''
            SELECT document_name, description, enables_next_node, is_project_blocking
            FROM node_output WHERE node_id = %s ORDER BY id
        ''', (node_id,))
        outputs = cur.fetchall()

        cur.execute('''
            SELECT s.name, s.abbreviation, ns.process_role, ns.is_deciding_authority
            FROM node_subject ns JOIN subject s ON s.id = ns.subject_id
            WHERE ns.node_id = %s ORDER BY s.name
        ''', (node_id,))
        subjects = cur.fetchall()

        cur.execute('''
            SELECT seq_no, problem_title, description
            FROM node_problem WHERE node_id = %s ORDER BY seq_no
        ''', (node_id,))
        problems = cur.fetchall()

        # Both directions in one pass, same shape as fetch_document_detail()'s
        # relations query — `edge_direction` tells the template whether
        # this node is the edge's `from` or `to` end, so a DIRECT edge
        # reads correctly from either side.
        cur.execute('''
            SELECT to_node_id AS other_node_id, direction, `character`, description,
                   'from' AS edge_direction
            FROM node_edge WHERE from_node_id = %s
            UNION ALL
            SELECT from_node_id AS other_node_id, direction, `character`, description,
                   'to' AS edge_direction
            FROM node_edge WHERE to_node_id = %s
        ''', (node_id, node_id))
        edges = cur.fetchall()

        cur.execute('''
            SELECT it.name AS installation_type_name, il.label AS intensity_label,
                   nv.specifics
            FROM node_variability nv
            JOIN installation_type it ON it.id = nv.installation_type_id
            JOIN intensity_level il ON il.code = nv.intensity_code
            WHERE nv.node_id = %s ORDER BY it.id
        ''', (node_id,))
        variability = cur.fetchall()

        # doc/PLAN.md §35, 2026-09-18, user-directed: a citation to a bare
        # EU-level norm (e.g. "EN 17124") now links to every national
        # jurisdiction's adoption in the corpus (load_process_layer.py's
        # match_citations()), so the same designation can appear more than
        # once here under different jurisdikce — sorted by identifier then
        # jurisdikce so those sibling rows sit next to each other instead
        # of being scattered by title.
        cur.execute('''
            SELECT nd.link_type, d.slug, d.identifier, d.title, d.jurisdikce
            FROM node_document nd JOIN Document d ON d.id = nd.document_id
            WHERE nd.node_id = %s ORDER BY nd.link_type, d.identifier, d.jurisdikce, d.title
        ''', (node_id,))
        documents = hide_slovak(cur.fetchall())

    return {"node": node, "description": description, "branches": branches,
            "inputs": inputs, "outputs": outputs, "subjects": subjects,
            "problems": problems, "edges": edges, "variability": variability,
            "documents": documents}


@app.route('/procesy')
def process_overview():
    """doc/PLAN.md §16/§20, 2026-09-17: browses the V02 process model
    (7 nodes, the installation-type variability matrix, the node→node
    graph) — the view does not compute a compliance pathway, it only
    surfaces the model layer D was meant to classify against (0 rows,
    postponed)."""
    overview = fetch_process_overview(get_db())
    return render_template('processes.html', **overview)


@app.route('/proces/<node_id>')
def process_detail(node_id):
    detail = fetch_node_detail(get_db(), node_id)
    if detail is None:
        abort(404)
    return render_template('process_detail.html', **detail)


@app.route('/fulltext/<int:doc_id>')
def fulltext(doc_id):
    """doc/REQUIREMENTS.md R1.7/R4.1, 2026-09-11: serves a document's
    locally-cached full text (populated by src/tools/fetch_fulltext.py,
    see Document.file_path), but only when its DocumentType is NOT flagged
    restricted_fulltext (copyrighted/paywalled standards — see
    src/tools/init_db.py's RESTRICTED_DOCUMENT_TYPES). This check runs
    server-side on every request, independent of whether the template
    happened to render a download link, so metadata (this route's mere
    existence, the document's title/type/etc.) stays publicly visible
    while the actual file content stays gated even against a guessed URL.
    The resolved path is also verified to stay inside FULLTEXT_DIR before
    being served, even though file_path only ever comes from our own
    trusted manifest — defense in depth against path traversal."""
    db = get_db()
    with db.cursor() as cur:
        cur.execute('''
            SELECT d.file_path, d.identifier, d.jurisdikce, d.slug, dt.restricted_fulltext
            FROM Document d
            LEFT JOIN DocumentType dt ON d.type_id = dt.id
            WHERE d.id = %s
        ''', (doc_id,))
        row = cur.fetchone()

    if row is None or not row['file_path'] or is_hidden_pending(row):
        abort(404)
    if row['restricted_fulltext']:
        abort(403)

    full_path = local_copy_path(row['file_path'])
    if full_path is None:
        abort(404)

    # GitHub issue #2: a downloaded HTML page is a foreign document with its
    # own scripts, so it is never rendered on our origin — it is offered as
    # a file (the readable version is /dokument/<slug>/text), and sandboxed
    # in case a browser opens it anyway. PDFs are still shown inline.
    is_html = full_path.suffix.lower() == '.html'
    response = send_file(full_path, as_attachment=is_html)
    response.headers['X-Content-Type-Options'] = 'nosniff'
    if is_html:  # a sandbox CSP would also stop browsers' built-in PDF viewers
        response.headers['Content-Security-Policy'] = "sandbox; default-src 'none'"
    return with_noindex(response, noindex_for(row))


def _rows_for_export(documents, doc_tags, doc_terms=None, editor=False):
    """doc/REQUIREMENTS.md R2.5/R4.1, 2026-09-11: projects each document
    row down to exactly EXPORT_FIELDS — deliberately excludes file_path/
    restricted_fulltext/id, which must never leave via bulk export (see
    /fulltext/<id> above for that separate, gated channel). With `editor`
    (a logged-in editor) the rows carry EDITOR_EXPORT_FIELDS: the export
    then serves as a work list of what to check."""
    rows = []
    for doc in documents:
        row = {
            'title': doc['title'] or '',
            'description': doc['description'] or '',
            'type_name': doc['type_name'] or '',
            'source_name': doc['source_name'] or '',
            'language': doc['language'] or '',
            'effective_date': str(doc['effective_date']) if doc['effective_date'] else '',
            'url': doc['url'] or '',
            'source_categories': ', '.join(doc_tags.get(doc['id'], [])),
            'keywords': ', '.join((doc_terms or {}).get(doc['id'], [])),
        }
        if editor:
            row = {'identifier': doc.get('identifier') or '', **row,
                   'record_url': url_for('document_detail', slug=doc['slug'], _external=True)
                   if doc.get('slug') else '',
                   'needs_review': '1' if doc.get('needs_review') else '0',
                   'review_reason': doc.get('review_reason') or ''}
        rows.append(row)
    return rows


def _export_csv(rows, fields=EXPORT_FIELDS):
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=fields)
    writer.writeheader()
    writer.writerows(rows)
    return Response(
        buf.getvalue(), mimetype='text/csv',
        headers={'Content-Disposition': 'attachment; filename=dokumenty.csv'})


def _export_json(rows):
    body = json.dumps(rows, ensure_ascii=False, indent=2)
    return Response(
        body, mimetype='application/json',
        headers={'Content-Disposition': 'attachment; filename=dokumenty.json'})


def _export_xml(rows, fields=EXPORT_FIELDS):
    root = Element('documents')
    for row in rows:
        doc_el = SubElement(root, 'document')
        for field in fields:
            SubElement(doc_el, field).text = row[field]
    body = tostring(root, encoding='unicode')
    return Response(
        body, mimetype='application/xml',
        headers={'Content-Disposition': 'attachment; filename=dokumenty.xml'})


@app.route('/export/<fmt>')
def export(fmt):
    """doc/REQUIREMENTS.md R2.5, 2026-09-11: exports the current
    filtered/searched result set (same q/type_id/source_id/category_id
    filters as index(); the old name keyword_id is accepted too) in csv,
    json, or xml — the FULL filtered set, not the on-screen LIMIT 100 page. Metadata-only per R4.1: never includes
    file_path/restricted_fulltext (see _rows_for_export() — that's the
    separate, gated /fulltext/<id> channel above)."""
    if fmt not in EXPORT_FORMATS:
        abort(400)

    db = get_db()
    filters = apply_vocab(parse_filters(request.args, include_sk=include_slovak(),
                                        review=review_filter()), db)
    if not has_column(db, 'Document', 'eu_act_subtype'):
        filters['eu_subtype'] = ''
    editor = bool(session.get('user_id'))
    documents, doc_tags = fetch_documents_with_tags(db, filters, limit=None)
    rows = _rows_for_export(documents, doc_tags, fetch_document_terms(db, [doc['id'] for doc in documents]),
                            editor=editor)
    fields = EDITOR_EXPORT_FIELDS if editor else EXPORT_FIELDS

    if fmt == 'csv':
        return _export_csv(rows, fields)
    if fmt == 'json':
        return _export_json(rows)
    return _export_xml(rows, fields)


if __name__ == '__main__':
    # Run the app in debug mode on port 5050
    app.run(debug=True, port=5050)
