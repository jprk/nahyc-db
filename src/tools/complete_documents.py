"""Completes the documents added from the candidate queue (issue #49).

A candidate accepted on /admin/candidates becomes a document with the metadata of
the queue only: no full text, description, versions, keywords or relations. This
batch gives each such document what the documents of the source surveys have, by
running the existing tools in the order they depend on each other:

1. **full text** — the records of the accepted candidates (data/accepted_candidates.json,
   source `Kandidáti`) whose text the manifest lacks are downloaded
   (fetch_fulltext.py --only), cleaned (extract_fulltext.py --only) and linked to
   their documents (sync_fulltext_paths.py --fill);
2. **validity** — check_validity.py for the acts not in its cache (the CELEX number
   of a new EU act, which steps 4 and 6 need);
3. **EU act subtype** — backfill_eu_act_subtype.py (the filter "Akt v přenesené
   pravomoci", "Prováděcí akt");
4. **description** — annotate_acts.py: the opening provision word for word, else one
   a model locates, else a checked approximate summary (the models are called only
   for acts whose text is new);
5. **versions** — refresh_act_versions.py: edition, effect and the publisher's page of
   the version, "Platnost od";
6. **keywords** — fetch_eurovoc.py, fetch_ics.py, extract_keywords.py (model, within
   `--budget` USD), document_terms.py;
7. **relations** — text_relations.py (IMPLEMENTS from the transposition footnote,
   ADOPTS between standards) and backfill_document_states.py (REPEALS, the date of
   the last check).

The batch works only when there is something to complete: a document of an accepted
candidate without keywords, or a legal act without a text, a description or the
edition of its version. Then, with --apply, it backs the database up first. Each step
is a tool that does nothing for the documents already complete, so running the batch
again is safe. Without --apply it lists what is missing and the steps it would run.

Run daily by the scheduler (scheduled_harvest.sh daily), so a candidate accepted
during the day is complete the next morning; it can also be run by hand right after
an acceptance.

Usage: .venv/bin/python src/tools/complete_documents.py [--apply] [--env-file FILE] [--budget USD]
"""
import argparse
import pathlib
import subprocess
import sys

import act_versions

BASE_DIR = pathlib.Path(__file__).resolve().parent
REPO_ROOT = BASE_DIR.parent.parent
CANDIDATE_SOURCE = "Kandidáti"
LEGAL_TYPES = act_versions.LEGAL_TYPES


def incomplete(cursor):
    """{document id: (identifier, [what is missing])} of the documents of accepted candidates."""
    cursor.execute(f"""
        SELECT d.id, d.identifier, t.name, d.file_path IS NOT NULL,
               COALESCE(d.description, '') <> '' OR d.popis_priblizny IS NOT NULL
                   OR COALESCE(d.review_reason, '') LIKE '%%doplnit ručně%%',
               EXISTS (SELECT 1 FROM DocumentTerm dt WHERE dt.document_id = d.id),
               EXISTS (SELECT 1 FROM DocumentVersion v WHERE v.document_id = d.id AND v.edition_label IS NOT NULL)
        FROM DocumentCandidate c JOIN Document d ON d.id = c.document_id
        LEFT JOIN DocumentType t ON t.id = d.type_id
        WHERE c.status = 'accepted'""")
    missing = {}
    for doc_id, identifier, type_name, has_text, has_description, has_terms, has_edition in cursor.fetchall():
        gaps = []
        if type_name in LEGAL_TYPES:
            if not has_text:
                gaps.append("plný text")
            elif not has_description:
                gaps.append("popis")
            if not has_edition:
                gaps.append("vydání verze")
        if not has_terms:
            gaps.append("klíčová slova")
        if gaps:
            missing[doc_id] = (identifier, gaps)
    return missing


def missing_texts():
    """[manifest key] of the records of accepted candidates without a downloaded text."""
    import fetch_fulltext as ff
    manifest = ff.load_manifest()
    keys = []
    for record, field, _url in ff.load_targets():
        if record.get("zdroj_dat") != CANDIDATE_SOURCE or not field.startswith("odkaz_"):
            continue
        key = ff.manifest_key(record["zdroj_dat"], record["znacka"], field)
        entry = manifest.get(key) or {}
        if entry.get("status") != "fetched" and not ff.is_permanent_failure(entry):
            keys.append(key)
    return keys


def steps(env_args, text_keys, budget):
    """[(name, argv)] of the batch, in order."""
    only = [a for key in text_keys for a in ("--only", key)]
    return [
        *([("plné texty", [f"fetch_fulltext.py", "--only", key]) for key in text_keys]),
        *([("vyčištěné texty", ["extract_fulltext.py", "--apply", *only])] if text_keys else []),
        ("cesty k textům", ["sync_fulltext_paths.py", "--fill", "--apply", *env_args]),
        ("platnost", ["check_validity.py", "--max-age", "36500", "--no-sheet", *env_args]),
        ("podtyp aktů EU", ["backfill_eu_act_subtype.py", "--apply", "--quiet", *env_args]),
        ("popisy (modely)", ["annotate_acts.py", "--locate", "--summarize", "--run", *env_args]),
        ("popisy", ["annotate_acts.py", "--apply", *env_args]),
        ("verze předpisů", ["refresh_act_versions.py", "--apply", *env_args]),
        ("EuroVoc", ["fetch_eurovoc.py", *env_args]),
        ("ICS", ["fetch_ics.py", *env_args]),
        ("klíčová slova (model)", ["extract_keywords.py", "--run", "--budget", str(budget), *env_args]),
        ("klíčová slova", ["document_terms.py", "--apply", *env_args]),
        ("vazby z textu", ["text_relations.py", "--apply", *env_args]),
        ("stavy a vazby REPEALS", ["backfill_document_states.py", "--apply", *env_args]),
    ]


def run(name, argv, python=sys.executable):
    print(f"--- {name}: {' '.join(argv)}", flush=True)
    result = subprocess.run([python, str(BASE_DIR / argv[0]), *argv[1:]], cwd=BASE_DIR)
    if result.returncode:
        print(f"--- {name}: exit status {result.returncode}", flush=True)
    return result.returncode == 0


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--apply", action="store_true", help="run the steps (a dry run lists them)")
    parser.add_argument("--env-file", default=None)
    parser.add_argument("--budget", type=float, default=3.0, help="USD at most for the keywords by the model")
    args = parser.parse_args(argv)
    import pymysql
    from dotenv import dotenv_values
    import testdb
    env_file = args.env_file or str(testdb.find_env_file(".env"))
    env = dotenv_values(env_file)
    conn = pymysql.connect(host=env["DB_HOST"], port=int(env.get("DB_PORT") or 3306), user=env["DB_USER"],
                           password=env["DB_PASSWORD"], database=env["DB_NAME"], charset="utf8mb4")
    try:
        missing = incomplete(conn.cursor())
    finally:
        conn.close()
    for doc_id, (identifier, gaps) in sorted(missing.items()):
        print(f"document {doc_id} ({identifier}): chybí {', '.join(gaps)}")
    print(f"{len(missing)} documents of accepted candidates to complete in {env['DB_NAME']}")
    if not missing:
        return 0
    text_keys = missing_texts()
    plan = steps(["--env-file", env_file], text_keys, args.budget)
    if not args.apply:
        for name, step in plan:
            print(f"would run {name}: {' '.join(step)}")
        print("dry run — add --apply")
        return 0
    if not run("záloha", ["backup_db.py", "--reason", "before_complete_documents", "--env-file", env_file]):
        return 1
    failed = [name for name, step in plan if not run(name, step)]
    conn = pymysql.connect(host=env["DB_HOST"], port=int(env.get("DB_PORT") or 3306), user=env["DB_USER"],
                           password=env["DB_PASSWORD"], database=env["DB_NAME"], charset="utf8mb4")
    try:
        left = incomplete(conn.cursor())
    finally:
        conn.close()
    for doc_id, (identifier, gaps) in sorted(left.items()):
        print(f"still incomplete: document {doc_id} ({identifier}): {', '.join(gaps)}")
    print(f"completed {len(missing) - len(left)} of {len(missing)} documents"
          + (f"; failed steps: {', '.join(failed)}" if failed else ""))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
