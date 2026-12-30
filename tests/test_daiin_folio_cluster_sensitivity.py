import unittest
from scripts.audit_daiin_folio_cluster_sensitivity import parse_ivtff, summarize_token

class DaiinFolioClusterSensitivityTests(unittest.TestCase):
    def test_parser_and_page_cluster_rates(self):
        fixture = """<f1r> <! $L=A>
<f1r.1,@P0> daiin foo daiin
<f1r.2,+P0> bar daiin
<f2r> <! $L=B>
<f2r.1,@P0> daiin bar
<f2r.2,+P0> bar daiin
<f2r.3,+P0> daiin daiin
"""
        pages, records, empty = parse_ivtff(fixture)
        self.assertEqual(pages, {"f1r": "A", "f2r": "B"})
        self.assertEqual(len(records), 5)
        self.assertEqual(empty, 0)
        self.assertEqual(sum(len(x["tokens"]) for x in records), 11)
        result = summarize_token(records, "daiin")
        self.assertEqual(result["token_occurrences"], 7)
        self.assertEqual(result["lines_containing_token"], 5)
        self.assertEqual(result["A"]["starting_lines"], 1)
        self.assertEqual(result["B"]["starting_lines"], 2)
        self.assertAlmostEqual(result["difference_A_minus_B"], -1/6)

    def test_annotation_and_alternative_spans_are_removed(self):
        fixture = """<f1r> <! $L=A>
<f1r.1,@P0> daiin<!@140;>{cth}[s:r].dain
"""
        _, records, _ = parse_ivtff(fixture)
        self.assertEqual(records[0]["tokens"], ["daiin", "dain"])

if __name__ == "__main__":
    unittest.main()
