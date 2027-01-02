import math
import unittest

from research.naibbe_retry_sumproduct import exact_retry_emission_logprobs


class ExactRetrySumProductTests(unittest.TestCase):
    def assert_distribution(self, result, expected):
        self.assertEqual(set(result), set(expected))
        for glyph, probability in expected.items():
            self.assertAlmostEqual(math.exp(result[glyph]), probability, places=12)
        self.assertAlmostEqual(sum(math.exp(x) for x in result.values()), 1.0, places=12)

    def test_retry_histories_are_summed_and_fallback_emits_last_rejection(self):
        # A two-card deck yields AB or BA with probability 1/2. BA is rejected;
        # after it exhausts the deck, the next attempt starts from a fresh deck.
        result = exact_retry_emission_logprobs(
            initial=(1, 1),
            start=(1, 1),
            accepted_glyph_by_pair={(0, 1): "accepted"},
            rejected_glyph_by_pair={(1, 0): "fallback"},
            max_attempts=2,
        )
        self.assert_distribution(result, {"accepted": 0.75, "fallback": 0.25})

    def test_reset_can_occur_between_the_two_draws_of_a_pair(self):
        # A one-card deck is exhausted by the first draw; the second draw must
        # use the freshly shuffled deck, so AA is the only possible pair.
        result = exact_retry_emission_logprobs(
            initial=(1,),
            start=(1,),
            accepted_glyph_by_pair={(0, 0): "aa"},
            rejected_glyph_by_pair={},
            max_attempts=1,
        )
        self.assert_distribution(result, {"aa": 1.0})

    def test_no_retry_case_matches_physical_order_probability(self):
        result = exact_retry_emission_logprobs(
            initial=(2, 1),
            start=(2, 1),
            accepted_glyph_by_pair={(0, 0): "aa", (0, 1): "ab", (1, 0): "ba"},
            rejected_glyph_by_pair={},
            max_attempts=1,
        )
        self.assert_distribution(result, {"aa": 1/3, "ab": 1/3, "ba": 1/3})

    def test_rejects_unclassified_pair(self):
        with self.assertRaisesRegex(ValueError, "unclassified"):
            exact_retry_emission_logprobs(
                initial=(1, 1), start=(1, 1),
                accepted_glyph_by_pair={(0, 1): "ab"},
                rejected_glyph_by_pair={},
                max_attempts=1,
            )


if __name__ == "__main__":
    unittest.main()
