"""Writes the relations of accepted candidates that exist only in the database into
data/document_relations_editor.json (issue #47).

Before issue #47 the acceptance of a candidate (app/candidates_admin.py) created its
`AMENDS` and `REPEALS` relations only in `document_relation`. load_document_relations.py
empties the table and loads it from the relation files, so a rebuild would lose them.
The acceptance now writes them to the editor file too; this script does it once for the
relations created before. It takes the rows that no relation file loads again and whose
note says they come from an accepted candidate ("přijatý kandidát", "přijatý zrušený
kandidát"); every other such row is only listed, for a decision by hand.

    .venv/bin/python src/tools/backfill_candidate_relations.py            # dry run
    .venv/bin/python src/tools/backfill_candidate_relations.py --apply
"""
import argparse
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import load_document_relations as ldr  # noqa: E402
from init_db import get_connection  # noqa: E402

CANDIDATE_NOTE = "přijatý"


def plan(missing):
    """(to write, to decide by hand) of `missing` (missing_from_sources() rows)."""
    write, other = [], []
    for row in missing:
        relation_id, from_name, relation_type, to_name, note = row
        named = not from_name.startswith("#") and not to_name.startswith("#")
        (write if CANDIDATE_NOTE in note and named else other).append(row)
    return write, other


def add_relations(relations, rows):
    """`relations` (the editor file) with the rows added once; returns the number added."""
    have = {(r["from_identifier"], r["to_identifier"], r["relation_type"]) for r in relations}
    added = 0
    for _, from_name, relation_type, to_name, note in rows:
        if (from_name, to_name, relation_type) not in have:
            relations.append({"from_identifier": from_name, "to_identifier": to_name,
                              "relation_type": relation_type, "note": note})
            have.add((from_name, to_name, relation_type))
            added += 1
    return added


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--apply", action="store_true", help="write data/document_relations_editor.json")
    args = parser.parse_args(argv)
    conn = get_connection()
    try:
        cursor = conn.cursor()
        resolved, _ = ldr.resolve_relations(ldr.load_relation_sources(), ldr.fetch_document_identifier_map(cursor))
        write, other = plan(ldr.missing_from_sources(cursor, ldr.dedupe_resolved_relations(resolved)))
    finally:
        conn.close()
    path = ldr.EDITOR_RELATIONS_PATH
    relations = json.loads(path.read_text(encoding="utf-8")) if path.exists() else []
    added = add_relations(relations, write)
    for relation_id, from_name, relation_type, to_name, note in write:
        print(f"zapsat {relation_id}: {from_name} {relation_type} {to_name}")
    for relation_id, from_name, relation_type, to_name, note in other:
        print(f"jen v databázi, rozhodnout ručně {relation_id}: {from_name} {relation_type} {to_name} ({note})")
    if args.apply and added:
        path.write_text(json.dumps(relations, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"{added} vazeb {'zapsáno do' if args.apply else 'k zápisu do'} {path}"
          + ("" if args.apply else " (bez --apply nic nezapisuje)"))


if __name__ == "__main__":
    main()
