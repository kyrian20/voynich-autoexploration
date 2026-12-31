import math
import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "research"))

from naibbe_stateful_inverse import respacing_chunk_logprob
from naibbe_respacing_exact import (
    BIGRAM_PROBABILITY,
    UNIGRAM_PROBABILITY,
    score_chunk_lengths,
)


class NaibbeInverseRespacingScoreTests(unittest.TestCase):
    def test_each_unigram_is_one_decision_not_two(self):
        self.assertAlmostEqual(
            respacing_chunk_logprob(1),
            math.log(UNIGRAM_PROBABILITY),
            places=14,
        )

    def test_terminal_singleton_is_forced(self):
        self.assertEqual(respacing_chunk_logprob(1, terminal=True), 0.0)

    def test_bigram_is_one_decision(self):
        self.assertAlmostEqual(
            respacing_chunk_logprob(2),
            math.log(BIGRAM_PROBABILITY),
            places=14,
        )

    def test_two_unigrams_with_forced_final_have_one_unigram_cost(self):
        # The decoder adds one nonterminal unigram cost per candidate and
        # removes it once if the last chunk is a forced singleton.
        raw = respacing_chunk_logprob(1) + respacing_chunk_logprob(1)
        corrected = raw - math.log(UNIGRAM_PROBABILITY)
        self.assertAlmostEqual(corrected, score_chunk_lengths((1, 1)), places=14)

    def test_mixed_segmentation_matches_exact_chunk_model(self):
        score = (
            respacing_chunk_logprob(1)
            + respacing_chunk_logprob(2)
            + respacing_chunk_logprob(1)
            - math.log(UNIGRAM_PROBABILITY)
        )
        self.assertAlmostEqual(score, score_chunk_lengths((1, 2, 1)), places=14)


if __name__ == "__main__":
    unittest.main()
