import json
import pathlib
import sys
import tempfile
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent.parent / "src" / "tools"))

import load_document_relations as ldr
from load_document_relations import resolve_relations, dedupe_resolved_relations


class ResolveRelationsTestCase(unittest.TestCase):
    def setUp(self):
        self.identifier_map = {"426/2021 Sb.": 101, "266/1994 Sb.": 42}

    def test_resolves_both_identifiers(self):
        relations = [{"from_identifier": "426/2021 Sb.", "to_identifier": "266/1994 Sb.",
                      "relation_type": "AMENDS", "note": "..."}]
        resolved, unresolved = resolve_relations(relations, self.identifier_map)
        self.assertEqual(unresolved, [])
        self.assertEqual(resolved[0]["from_document_id"], 101)
        self.assertEqual(resolved[0]["to_document_id"], 42)

    def test_unknown_from_identifier_goes_to_review_queue(self):
        relations = [{"from_identifier": "999/9999 Sb.", "to_identifier": "266/1994 Sb.",
                      "relation_type": "AMENDS"}]
        resolved, unresolved = resolve_relations(relations, self.identifier_map)
        self.assertEqual(resolved, [])
        self.assertIn("from_identifier '999/9999 Sb.' not found", unresolved[0]["_problems"])

    def test_unknown_to_identifier_goes_to_review_queue(self):
        relations = [{"from_identifier": "426/2021 Sb.", "to_identifier": "0/0000 Sb.",
                      "relation_type": "AMENDS"}]
        resolved, unresolved = resolve_relations(relations, self.identifier_map)
        self.assertEqual(resolved, [])
        self.assertEqual(len(unresolved), 1)

    def test_unrecognized_relation_type_goes_to_review_queue_not_a_guess(self):
        relations = [{"from_identifier": "426/2021 Sb.", "to_identifier": "266/1994 Sb.",
                      "relation_type": "SUPERSEDES"}]
        resolved, unresolved = resolve_relations(relations, self.identifier_map)
        self.assertEqual(resolved, [])
        self.assertIn("unrecognized relation_type 'SUPERSEDES'", unresolved[0]["_problems"])

    def test_national_equivalent_is_a_valid_relation_type(self):
        # doc/PLAN.md §15: the new CZ<->SK relation type.
        relations = [{"from_identifier": "426/2021 Sb.", "to_identifier": "266/1994 Sb.",
                      "relation_type": "NATIONAL_EQUIVALENT"}]
        resolved, unresolved = resolve_relations(relations, self.identifier_map)
        self.assertEqual(unresolved, [])
        self.assertEqual(resolved[0]["relation_type"], "NATIONAL_EQUIVALENT")


class DedupeResolvedRelationsTestCase(unittest.TestCase):
    """doc/PLAN.md §15 follow-up: document_relations_split.json is written
    per raw Sinay_Zakony spreadsheet row, before deduplicate_db.py merges
    duplicate rows -- the same CZ+SK pair can legitimately appear twice,
    resolving to an identical (from, to, relation_type) triple that would
    otherwise violate document_relation's unique constraint on insert."""

    def test_exact_duplicate_triple_is_dropped(self):
        resolved = [
            {"from_document_id": 71, "to_document_id": 72, "relation_type": "NATIONAL_EQUIVALENT"},
            {"from_document_id": 71, "to_document_id": 72, "relation_type": "NATIONAL_EQUIVALENT"},
        ]
        self.assertEqual(len(dedupe_resolved_relations(resolved)), 1)

    def test_different_relation_type_for_same_pair_is_kept(self):
        resolved = [
            {"from_document_id": 1, "to_document_id": 2, "relation_type": "AMENDS"},
            {"from_document_id": 1, "to_document_id": 2, "relation_type": "IMPLEMENTS"},
        ]
        self.assertEqual(len(dedupe_resolved_relations(resolved)), 2)

    def test_no_duplicates_is_unchanged(self):
        resolved = [
            {"from_document_id": 1, "to_document_id": 2, "relation_type": "AMENDS"},
            {"from_document_id": 3, "to_document_id": 4, "relation_type": "ADOPTS"},
        ]
        self.assertEqual(dedupe_resolved_relations(resolved), resolved)


class NamesTestCase(unittest.TestCase):
    """doc/MPO_PRIPOMINKY.md, krok 1: a document without an identifier is named by
    the designation made of its address; a designation renamed by a correction is
    followed in every relation file."""

    class Cursor:
        def __init__(self, rows):
            self.rows = rows

        def execute(self, sql, params=None):
            pass

        def fetchall(self):
            return self.rows

    def test_a_document_without_identifier_is_named_by_its_address(self):
        from fulltext_keys import url_designation
        names = ldr.fetch_document_identifier_map(self.Cursor([(1, "A", "https://a"), (2, None, "https://b"),
                                                               (3, None, None)]))
        self.assertEqual(names, {"A": 1, url_designation("https://b"): 2})

    def test_renamed_designations_are_followed(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        path = pathlib.Path(tmp.name) / "auto.json"
        path.write_text(json.dumps([{"from_identifier": "x", "to_identifier": "2018/858/ES", "relation_type": "IMPLEMENTS"}]),
                        encoding="utf-8")
        original = (ldr.RELATIONS_PATH, ldr.AUTO_RELATIONS_PATH, ldr.SPLIT_RELATIONS_PATH,
                    ldr.VARIANTS_RELATIONS_PATH, ldr.VALIDITY_RELATIONS_PATH, ldr.EDITOR_RELATIONS_PATH)
        missing = pathlib.Path(tmp.name) / "missing.json"
        (ldr.RELATIONS_PATH, ldr.AUTO_RELATIONS_PATH, ldr.SPLIT_RELATIONS_PATH, ldr.VARIANTS_RELATIONS_PATH,
         ldr.VALIDITY_RELATIONS_PATH, ldr.EDITOR_RELATIONS_PATH) = (missing, path, missing, missing, missing, missing)
        try:
            relations = ldr.load_relation_sources({"2018/858/ES": {"changes": {"znacka": "(EU) 2018/858 [SK]"}}})
        finally:
            (ldr.RELATIONS_PATH, ldr.AUTO_RELATIONS_PATH, ldr.SPLIT_RELATIONS_PATH, ldr.VARIANTS_RELATIONS_PATH,
             ldr.VALIDITY_RELATIONS_PATH, ldr.EDITOR_RELATIONS_PATH) = original
        self.assertEqual(relations[0]["to_identifier"], "(EU) 2018/858 [SK]")


class LoadRelationSourcesTestCase(unittest.TestCase):
    """doc/PLAN.md §15: a third source file (build-time NATIONAL_EQUIVALENT
    pairs) is merged in alongside the existing two — missing files are
    silently skipped, not an error, same as before."""

    def setUp(self):
        self.tmpdir = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmpdir.cleanup)
        base = pathlib.Path(self.tmpdir.name)
        self.hand = base / "document_relations.json"
        self.auto = base / "document_relations_auto.json"
        self.split = base / "document_relations_split.json"
        self.variants = base / "document_relations_variants.json"
        self.validity = base / "document_relations_validity.json"
        self.editor = base / "document_relations_editor.json"

        self._orig = (ldr.RELATIONS_PATH, ldr.AUTO_RELATIONS_PATH, ldr.SPLIT_RELATIONS_PATH,
                      ldr.VARIANTS_RELATIONS_PATH, ldr.VALIDITY_RELATIONS_PATH, ldr.EDITOR_RELATIONS_PATH)
        (ldr.RELATIONS_PATH, ldr.AUTO_RELATIONS_PATH, ldr.SPLIT_RELATIONS_PATH, ldr.VARIANTS_RELATIONS_PATH,
         ldr.VALIDITY_RELATIONS_PATH, ldr.EDITOR_RELATIONS_PATH) = (self.hand, self.auto, self.split, self.variants,
                                                                    self.validity, self.editor)
        self.addCleanup(self._restore_paths)

    def _restore_paths(self):
        (ldr.RELATIONS_PATH, ldr.AUTO_RELATIONS_PATH, ldr.SPLIT_RELATIONS_PATH,
         ldr.VARIANTS_RELATIONS_PATH, ldr.VALIDITY_RELATIONS_PATH, ldr.EDITOR_RELATIONS_PATH) = self._orig

    def test_merges_all_three_when_present(self):
        self.hand.write_text(json.dumps([{"relation_type": "AMENDS"}]), encoding="utf-8")
        self.auto.write_text(json.dumps([{"relation_type": "ADOPTS"}]), encoding="utf-8")
        self.split.write_text(json.dumps([{"relation_type": "NATIONAL_EQUIVALENT"}]), encoding="utf-8")
        relations = ldr.load_relation_sources()
        self.assertEqual(
            sorted(r["relation_type"] for r in relations),
            ["ADOPTS", "AMENDS", "NATIONAL_EQUIVALENT"])

    def test_the_language_variants_file_is_read_too_and_its_type_is_valid(self):
        self.variants.write_text(json.dumps([{"relation_type": "TRANSLATION_OF"}]), encoding="utf-8")
        self.assertEqual([r["relation_type"] for r in ldr.load_relation_sources()], ["TRANSLATION_OF"])
        self.assertIn("TRANSLATION_OF", ldr.VALID_RELATION_TYPES)

    def test_the_validity_file_is_read_too(self):
        self.validity.write_text(json.dumps([{"relation_type": "REPEALS"}]), encoding="utf-8")
        self.assertEqual([r["relation_type"] for r in ldr.load_relation_sources()], ["REPEALS"])

    def test_the_editor_file_is_read_too_and_its_type_is_valid(self):
        self.editor.write_text(json.dumps([{"relation_type": "ENACTED_AS"}]), encoding="utf-8")
        self.assertEqual([r["relation_type"] for r in ldr.load_relation_sources()], ["ENACTED_AS"])
        self.assertIn("ENACTED_AS", ldr.VALID_RELATION_TYPES)

    def test_missing_split_file_is_silently_skipped(self):
        self.hand.write_text(json.dumps([{"relation_type": "AMENDS"}]), encoding="utf-8")
        self.auto.write_text(json.dumps([]), encoding="utf-8")
        # self.split intentionally never written
        relations = ldr.load_relation_sources()
        self.assertEqual(relations, [{"relation_type": "AMENDS"}])



class RelationsOnlyInTheDatabaseTestCase(unittest.TestCase):
    """issue #47: a relation the files lack is listed and kept, not dropped by the TRUNCATE."""

    class Cursor:
        def __init__(self, rows):
            self.rows = rows

        def execute(self, sql, params=None):
            self.sql = sql

        def fetchall(self):
            return self.rows

    def test_a_relation_the_files_lack_is_found_by_name(self):
        rows = [(1, 10, 20, "AMENDS", "Novela (přijatý kandidát).", "87/2025 Sb.", None, "458/2000 Sb.", None),
                (2, 11, 21, "REPEALS", "", None, "https://example.test/strategie", "1/2000 Sb.", None),
                (3, 12, 22, "IMPLEMENTS", "", "1/2001 Sb.", None, "2001/1/ES", None)]
        resolved = [{"from_document_id": 12, "to_document_id": 22, "relation_type": "IMPLEMENTS"}]
        from fulltext_keys import url_designation
        self.assertEqual(ldr.missing_from_sources(self.Cursor(rows), resolved), [
            (1, "87/2025 Sb.", "AMENDS", "458/2000 Sb.", "Novela (přijatý kandidát)."),
            (2, url_designation("https://example.test/strategie"), "REPEALS", "1/2000 Sb.", "")])

    def test_backfill_writes_only_the_relations_of_accepted_candidates_once(self):
        import backfill_candidate_relations as b
        missing = [(361, "87/2025 Sb.", "AMENDS", "458/2000 Sb.", "Novela podle nálezu sledovaného zdroje (přijatý kandidát)."),
                   (367, "508/2025 Sb.", "REPEALS", "513/2021 Sb.", "Zrušující předpis (přijatý zrušený kandidát)."),
                   (331, "(EU) 2018/858 [SK]", "REPEALS", "2007/46/ES", "Zrušující předpis podle cellar.")]
        write, other = b.plan(missing)
        self.assertEqual([r[0] for r in write], [361, 367])
        self.assertEqual([r[0] for r in other], [331])
        relations = [{"from_identifier": "87/2025 Sb.", "to_identifier": "458/2000 Sb.", "relation_type": "AMENDS",
                      "note": "x"}]
        self.assertEqual(b.add_relations(relations, write), 1)
        self.assertEqual(b.add_relations(relations, write), 0)
        self.assertEqual(len(relations), 2)

if __name__ == "__main__":
    unittest.main()
