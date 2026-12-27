import importlib.util
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("retry_audit", ROOT / "research/naibbe_retry_denominator_audit.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)

class RetryDenominatorAuditTests(unittest.TestCase):
    def test_pinned_mapping_has_23_letter_alphabet_and_529_pairs(self):
        mapping, letters, sha = MODULE.load_map(ROOT / "research/vendor/naibbe-tables-5145f526.csv")
        self.assertEqual(len(letters), 23)
        self.assertEqual(len(mapping), 414)
        self.assertEqual(sha, "4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec")
        result = MODULE.calculate(mapping, letters)
        self.assertEqual(result["pair_count"], 529)
        self.assertEqual(result["alphabet"], "abcdefghilmnopqrstuvxyz")
        self.assertAlmostEqual(result["mean_percent_valid_pairs"], 0.0066351592889, places=10)
        self.assertAlmostEqual(result["pair_probabilities"]["ue"], 0.0134305618187, places=10)

    def test_invalid_26_letter_denominator_explains_prior_mean(self):
        mapping, letters, _ = MODULE.load_map(ROOT / "research/vendor/naibbe-tables-5145f526.csv")
        result = MODULE.calculate(mapping, letters)
        self.assertAlmostEqual(
            result["mean_probability_if_wrong_26x26_denominator"] * 100,
            0.0051923066033, places=10
        )

if __name__ == "__main__":
    unittest.main()
