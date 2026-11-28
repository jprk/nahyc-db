"""Completing the documents added from the candidate queue (issue #49):
text_relations.py (IMPLEMENTS from the transposition footnote, ADOPTS between
standards), the two fixes of act_provisions.py found on the accepted acts
(345/2002 Sb., 586/1992 Sb.) and complete_documents.py (what is missing, the order
of the steps). No network, no model, no database."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src" / "tools"))

import act_provisions as ap  # noqa: E402
import complete_documents as cdoc  # noqa: E402
import text_relations as tr  # noqa: E402

TAX_ACT = """ZÁKON
o daních z příjmů
§ 1
Tento zákon zapracovává příslušné předpisy Evropské unie137) a upravuje
a) daň z příjmů fyzických osob,
b) daň z příjmů právnických osob.
ČÁST PRVNÍ
DAŇ Z PŘÍJMŮ FYZICKÝCH OSOB
§ 2
Poplatníci
1) Článek 25 Rozhodnutí Evropského parlamentu (2005/684/ES, Euratom).
137) Směrnice Rady 2011/96/EU ze dne 30. listopadu 2011 o společném systému zdanění, ve znění směrnice Rady 2013/13/EU.
Směrnice Rady 2009/133/ES ze dne 19. října 2009 o společném systému zdanění při fúzích, ve znění směrnice Rady 2013/13/EU.
138) Zákon č. 236/1995 Sb., o platu.
"""
NOTIFIED = """VYHLÁŠKA
§ 1
Tato vyhláška byla oznámena v souladu se směrnicí Evropského parlamentu a Rady 98/34/ES ze dne 22. června 1998.
§ 2
Schvalování typu a ověřování podléhají měřidla, jejichž druhy jsou uvedeny v příloze.
"""


def doc(doc_id, identifier, type_name="Zákon", jurisdikce=None, language="CS", title=""):
    return {"id": doc_id, "identifier": identifier, "title": title or identifier, "language": language,
            "jurisdikce": jurisdikce, "file_path": None, "type": type_name}


class ProvisionFixesTestCase(unittest.TestCase):
    def test_provision_before_the_first_part_ends_at_its_heading(self):
        p = ap.opening_provision(TAX_ACT)
        self.assertTrue(p["usable"])
        self.assertTrue(p["text"].endswith("b) daň z příjmů právnických osob."))
        self.assertNotIn("ČÁST PRVNÍ", p["text"])

    def test_notification_is_not_a_subject(self):
        self.assertEqual(ap.opening_provision(NOTIFIED)["reason"],
                         "ustanovení je jen oznámení podle směrnice o technických předpisech")


class ImplementsTestCase(unittest.TestCase):
    def test_footnote_and_transposed_acts(self):
        self.assertTrue(tr.footnote(TAX_ACT, "137").startswith("137) Směrnice Rady 2011/96/EU"))
        self.assertNotIn("236/1995", tr.footnote(TAX_ACT, "137"))
        # each line names one act; the amending directive 2013/13/EU named later in the line is not taken
        self.assertEqual(tr.transposed_keys(TAX_ACT), ["EU:2011/96", "EU:2009/133"])

    def test_lettered_footnote_is_a_note_of_its_own(self):
        # 458/2000 Sb.: "1)" lists the transposed directives, "1a)" the directly applicable regulations
        text = ("§ 1\nTento zákon zapracovává příslušné předpisy Evropské unie1) a upravuje\n§ 2\n"
                "1) Směrnice Evropského parlamentu a Rady (EU) 2024/1788 ze dne 13. června 2024.\n"
                "1a) Nařízení Evropského parlamentu a Rady (EU) 2024/1789 ze dne 13. června 2024.\n")
        self.assertEqual(tr.transposed_keys(text), ["EU:2024/1788"])

    def test_relation_only_to_the_czech_version_of_an_act_in_the_database(self):
        documents = [doc(1, "586/1992 Sb."), doc(2, "2011/96/EU", "Směrnice EU"),
                     doc(3, "2011/96/EU [EN]", "Směrnice EU", language="EN"), doc(4, "2013/13/EU", "Směrnice EU")]
        pairs = tr.implements(documents, {1: TAX_ACT})
        self.assertEqual([(a["id"], b["id"]) for a, b in pairs], [(1, 2)])

    def test_an_eu_act_or_a_text_without_the_clause_gives_nothing(self):
        documents = [doc(1, "(EU) 2018/2001", "Směrnice EU"), doc(2, "2011/96/EU", "Směrnice EU")]
        self.assertEqual(tr.implements(documents, {1: TAX_ACT}), [])
        self.assertEqual(tr.transposed_keys(NOTIFIED), [])


class AdoptsAndNewTestCase(unittest.TestCase):
    def test_adopts_and_only_new_relations(self):
        documents = [doc(1, "ČSN EN ISO 11114-4", "Norma", "CZ"), doc(2, "ISO 11114-4", "Norma", "mezinárodní"),
                     doc(3, "ČSN EN 1717", "Norma", "CZ")]
        found = tr.find(documents, {})
        self.assertEqual([(r["relation_type"], r["_ids"]) for r in found], [("ADOPTS", (1, 2))])
        self.assertEqual(tr.new_relations(found, {(1, 2, "ADOPTS")}), [])
        self.assertEqual(len(tr.new_relations(found, set())), 1)


class IncompleteTestCase(unittest.TestCase):
    class Cursor:
        def __init__(self, rows):
            self.rows = rows

        def execute(self, sql, params=None):
            self.sql = sql

        def fetchall(self):
            return self.rows

    def test_what_is_missing(self):
        rows = [(1, "586/1992 Sb.", "Zákon", 1, 1, 1, 1),        # complete
                (2, "(EU) 2022/996", "Nařízení EU", 0, 0, 0, 0),  # nothing yet
                (3, "345/2002 Sb.", "Vyhláška", 1, 0, 1, 1),      # no description
                (4, "ČSN EN IEC 60079-29-0", "Norma", 0, 0, 0, 1)]  # a standard: only keywords
        missing = cdoc.incomplete(self.Cursor(rows))
        self.assertEqual(missing, {2: ("(EU) 2022/996", ["plný text", "vydání verze", "klíčová slova"]),
                                   3: ("345/2002 Sb.", ["popis"]),
                                   4: ("ČSN EN IEC 60079-29-0", ["klíčová slova"])})

    def test_order_of_the_steps(self):
        names = [name for name, _ in cdoc.steps(["--env-file", "x"], ["Kandidáti|108/2011 Sb.|odkaz_hlavni"], 1.0)]
        self.assertEqual(names[:3], ["plné texty", "vyčištěné texty", "cesty k textům"])
        # validity (the CELEX numbers) before the subtype, the descriptions and the versions
        self.assertLess(names.index("platnost"), names.index("verze předpisů"))
        self.assertLess(names.index("platnost"), names.index("podtyp aktů EU"))
        self.assertLess(names.index("klíčová slova (model)"), names.index("klíčová slova"))
        self.assertEqual(names[-2:], ["vazby z textu", "stavy a vazby REPEALS"])
        without_texts = [name for name, _ in cdoc.steps([], [], 1.0)]
        self.assertNotIn("plné texty", without_texts)


class PublicationAppTestCase(unittest.TestCase):
    """The application hides a document not public yet from a visitor, not from an editor."""

    def setUp(self):
        import os
        os.environ.setdefault("SECRET_KEY", "unit-test")
        sys.path.insert(0, str(ROOT))
        import app.app as webapp
        self.webapp = webapp

    def run_in_request(self, logged_in, has_column, fn):
        from unittest import mock
        db = mock.MagicMock()
        db.cursor.return_value.__enter__.return_value.fetchall.return_value = [{"slug": "eu-2022-996"}]
        with self.webapp.app.test_request_context("/"), \
                mock.patch.object(self.webapp, "get_db", return_value=db), \
                mock.patch.object(self.webapp.publication, "has_column", return_value=has_column):
            if logged_in:
                self.webapp.session["user_id"] = 1
            return fn()

    def test_visitor(self):
        condition, _ = self.run_in_request(False, True, lambda: self.webapp.visible_condition(False))
        self.assertIn("pending_completion, 0) = 0", condition)
        self.assertTrue(self.run_in_request(False, True,
                                            lambda: self.webapp.is_hidden_pending({"slug": "eu-2022-996"})))
        rows = [{"other_slug": "eu-2022-996", "jurisdikce": "EU", "identifier": "(EU) 2022/996"},
                {"other_slug": "458-2000-sb", "jurisdikce": "CZ", "identifier": "458/2000 Sb."}]
        kept = self.run_in_request(False, True, lambda: self.webapp.hide_slovak(rows))
        self.assertEqual([r["other_slug"] for r in kept], ["458-2000-sb"])

    def test_editor_and_a_database_without_the_column(self):
        condition, _ = self.run_in_request(True, True, lambda: self.webapp.visible_condition(True))
        self.assertEqual(condition, "")
        self.assertFalse(self.run_in_request(True, True,
                                             lambda: self.webapp.is_hidden_pending({"slug": "eu-2022-996"})))
        condition, _ = self.run_in_request(False, False, lambda: self.webapp.visible_condition(True))
        self.assertEqual(condition, "")


if __name__ == "__main__":
    unittest.main()
