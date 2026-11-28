"""Relations of a document to the other documents of the database that the
document itself states (issue #49): a document added later (an accepted
candidate) gets them as well as the documents of the source surveys.

* **IMPLEMENTS** — a Czech act names the EU acts it transposes in the footnote of
  its sentence "Tento zákon (Tato vyhláška, Toto nařízení) zapracovává příslušné
  předpisy Evropské unie<n>)" (e.g. zákon č. 586/1992 Sb., § 1, footnote 137). Each
  line of the footnote starts with one EU act; acts named later in the line ("ve
  znění směrnice …") are its amendments and are not taken. A relation is made only
  to an EU act the database has, in its Czech version.
* **ADOPTS** — a national standard (ČSN, STN, DIN …) adopts the international or
  European standard of the same core designation (link_document_relations_auto.py,
  `international_core()`: "ČSN EN ISO 19880-1" adopts "ISO 19880-1").

Every relation found goes to data/document_relations_text.json (a state file;
load_document_relations.py loads it on a rebuild); `--apply` inserts into
`document_relation` those the database does not have yet. Nothing is ever
deleted. Dry run without --apply.

Usage: .venv/bin/python src/tools/text_relations.py [--apply] [--env-file FILE] [--only IDENTIFIER ...]
"""
import argparse
import json
import pathlib
import re
import sys

import citation_closure as cc
import link_document_relations_auto as auto
import state_paths

BASE_DIR = pathlib.Path(__file__).resolve().parent
RELATIONS_PATH = state_paths.data_file("document_relations_text.json")
NOTE_IMPLEMENTS = "Předpis uvádí akt EU v poznámce k větě o zapracování předpisů EU (text_relations.py)."
NOTE_ADOPTS = "Norma přejímá normu se stejným základním označením (text_relations.py)."

_TRANSPOSES = re.compile(r"(?:zákon|vyhláška|nařízení|předpis)\s+zapracováv\w*\s+(?:příslušn\w+\s+)?"
                         r"(?:předpis\w*|směrnic\w*)[^.]{0,200}?(\d{1,3})\)", re.I)
_FOOTNOTE_START = re.compile(r"^(\d{1,3}[a-z]?|\*+)\)\s", re.M)


def footnote(text, number):
    """The text of footnote `number`) of a clean text: from its line to the next
    footnote's line (the last occurrence: the notes are at the end of the text)."""
    starts = [(m.start(), m.group(1)) for m in _FOOTNOTE_START.finditer(text)]
    for i in range(len(starts) - 1, -1, -1):
        position, label = starts[i]
        if label == number:
            end = starts[i + 1][0] if i + 1 < len(starts) else len(text)
            return text[position:end]
    return ""


def transposed_keys(text):
    """The keys of the EU acts a Czech act transposes (`EU:2011/96`), in order."""
    keys = []
    for m in _TRANSPOSES.finditer(text or ""):
        note = footnote(text, m.group(1))
        for line in note.splitlines():
            first = next((c for c in cc.citations(line) if c.family == "EU"), None)
            if first and first.key not in keys:
                keys.append(first.key)
    return keys


def is_czech_act(doc):
    keys = cc.own_keys(doc["identifier"], doc["title"])
    return len(keys) == 1 and next(iter(keys)).startswith("CZ:") and (doc["language"] or "CS").upper() == "CS"


def eu_documents(documents):
    """{EU key: document} — the Czech version of each EU act (no [EN]/[SK] variant)."""
    found = {}
    for doc in documents:
        identifier = doc["identifier"] or ""
        if "[" in identifier or (doc["language"] or "CS").upper() != "CS":
            continue
        keys = cc.own_keys(identifier, doc["title"])
        if len(keys) == 1 and next(iter(keys)).startswith("EU:"):
            found.setdefault(next(iter(keys)), doc)
    return found


def implements(documents, texts):
    """[(from document, to document)] from the transposition footnotes."""
    targets = eu_documents(documents)
    pairs = []
    for doc in documents:
        text = texts.get(doc["id"])
        if not text or not is_czech_act(doc):
            continue
        for key in transposed_keys(text):
            if key in targets and targets[key]["id"] != doc["id"]:
                pairs.append((doc, targets[key]))
    return pairs


def adopts(documents):
    """[(national standard, international or European standard)] of one core designation."""
    records = [{"znacka": d["identifier"], "jurisdikce": d["jurisdikce"], "_doc": d}
               for d in documents if d["type"] == "Norma" and d["identifier"]]
    return [(child["_doc"], parent["_doc"]) for child, parent in auto.find_localization_pairs(records)]


def find(documents, texts):
    """The relations [{"from_identifier", "to_identifier", "relation_type", "note", ids}]."""
    out = []
    for a, b in implements(documents, texts):
        out.append({"from_identifier": a["identifier"], "to_identifier": b["identifier"],
                    "relation_type": "IMPLEMENTS", "note": NOTE_IMPLEMENTS, "_ids": (a["id"], b["id"])})
    for a, b in adopts(documents):
        out.append({"from_identifier": a["identifier"], "to_identifier": b["identifier"],
                    "relation_type": "ADOPTS", "note": NOTE_ADOPTS, "_ids": (a["id"], b["id"])})
    return out


def new_relations(found, existing):
    """The relations of `found` not in `existing` {(from id, to id, type)}."""
    return [r for r in found if (*r["_ids"], r["relation_type"]) not in existing]


def save(found, path=RELATIONS_PATH):
    rows = sorted(({k: v for k, v in r.items() if k != "_ids"} for r in found),
                  key=lambda r: (r["relation_type"], r["from_identifier"], r["to_identifier"]))
    pathlib.Path(path).write_text(json.dumps(rows, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


def load_documents(cursor):
    cursor.execute("SELECT d.id, d.identifier, d.title, d.language, d.jurisdikce, d.file_path, t.name "
                   "FROM Document d LEFT JOIN DocumentType t ON t.id = d.type_id")
    return [{"id": r[0], "identifier": (r[1] or "").strip(), "title": r[2], "language": r[3], "jurisdikce": r[4],
             "file_path": r[5], "type": r[6]} for r in cursor.fetchall()]


def load_texts(documents, clean_dir):
    texts = {}
    for doc in documents:
        if doc["file_path"]:
            path = pathlib.Path(clean_dir) / (pathlib.Path(doc["file_path"]).stem + ".txt")
            if path.is_file():
                texts[doc["id"]] = path.read_text(encoding="utf-8", errors="replace")
    return texts


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--apply", action="store_true", help="write the file and insert the new relations")
    parser.add_argument("--env-file", default=None)
    parser.add_argument("--only", nargs="+", default=None, metavar="IDENTIFIER",
                        help="list and insert only the relations of these documents (either end)")
    args = parser.parse_args(argv)
    import pymysql
    from dotenv import dotenv_values
    import extract_fulltext
    import testdb
    env = dotenv_values(args.env_file or str(testdb.find_env_file(".env")))
    conn = pymysql.connect(host=env["DB_HOST"], port=int(env.get("DB_PORT") or 3306), user=env["DB_USER"],
                           password=env["DB_PASSWORD"], database=env["DB_NAME"], charset="utf8mb4")
    try:
        cur = conn.cursor()
        documents = load_documents(cur)
        found = find(documents, load_texts(documents, extract_fulltext.OUTPUT_DIR))
        cur.execute("SELECT from_document_id, to_document_id, relation_type FROM document_relation")
        existing = {tuple(r) for r in cur.fetchall()}
        new = new_relations(found, existing)
        if args.only:
            only = set(args.only)
            new = [r for r in new if r["from_identifier"] in only or r["to_identifier"] in only]
        for r in new:
            print(f"{r['relation_type']}: {r['from_identifier']} -> {r['to_identifier']}")
        counts = {t: sum(r["relation_type"] == t for r in found) for t in ("IMPLEMENTS", "ADOPTS")}
        print(f"found {counts['IMPLEMENTS']} IMPLEMENTS and {counts['ADOPTS']} ADOPTS, {len(new)} not in {env['DB_NAME']}"
              + ("" if args.apply else " (dry run — add --apply)"))
        if args.apply:
            save(found)
            for r in new:
                cur.execute("INSERT INTO document_relation (from_document_id, to_document_id, relation_type, note) "
                            "VALUES (%s, %s, %s, %s)", (*r["_ids"], r["relation_type"], r["note"]))
            conn.commit()
    finally:
        conn.close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
