import math
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "research"))
from naibbe_respacing_exact import (
    BIGRAM_PROBABILITY, UNIGRAM_PROBABILITY, enumerate_segmentations,
    score_chunk_lengths, segmentation_probability,
    total_segmentation_probability,
)


class ExactRespacingPriorTests(unittest.TestCase):
    def test_pinned_probabilities(self):
        self.assertEqual(UNIGRAM_PROBABILITY, 17 / 36)
        self.assertEqual(BIGRAM_PROBABILITY, 19 / 36)

    def test_terminal_singleton_is_forced_not_penalized(self):
        self.assertEqual(score_chunk_lengths((1,)), 0.0)
        self.assertAlmostEqual(segmentation_probability((1,)), 1.0)
        self.assertAlmostEqual(
            segmentation_probability((2, 1)), 19 / 36
        )

    def test_nonterminal_singleton_and_bigram_have_correct_cost(self):
        self.assertAlmostEqual(segmentation_probability((1, 2)),
                               (17 / 36) * (19 / 36))
        self.assertAlmostEqual(segmentation_probability((2, 2)),
                               (19 / 36) * (19 / 36))

    def test_all_toy_stream_lengths_normalize_exactly(self):
        for n_letters in range(0, 25):
            with self.subTest(n_letters=n_letters):
                self.assertAlmostEqual(
                    total_segmentation_probability(n_letters), 1.0,
                    places=12,
                )

    def test_enumeration_is_complete_and_unique(self):
        self.assertEqual(set(enumerate_segmentations(4)), {
            (1, 1, 1, 1), (1, 1, 2), (1, 2, 1),
            (2, 1, 1), (2, 2),
        })

    def test_invalid_chunk_lengths_rejected(self):
        for chunks in ((0,), (3,), (1, 1.0), (-1,), (True,)):
            with self.subTest(chunks=chunks):
                with self.assertRaises(ValueError):
                    score_chunk_lengths(chunks)


if __name__ == "__main__":
    unittest.main(verbosity=2)
