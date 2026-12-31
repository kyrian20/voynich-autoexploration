import unittest

from research.naibbe_respacing_exact import (
    BIGRAM_PROB,
    UNIGRAM_PROB,
    segment_log_probability,
    segmentation_probability,
    segmentations,
)


class ExactRespacingTests(unittest.TestCase):
    def test_terminal_singleton_is_forced(self):
        # The first chunk is stochastic; only the final singleton is forced.
        self.assertAlmostEqual(
            segmentation_probability("abc", ("a", "bc")),
            (17 / 36) * (19 / 36),
        )
        self.assertAlmostEqual(segmentation_probability("abc", ("ab", "c")), 19 / 36)

    def test_terminal_bigram_is_stochastic(self):
        self.assertAlmostEqual(segmentation_probability("ab", ("ab",)), 19 / 36)

    def test_all_segmentations_sum_to_one_through_length_24(self):
        for length in range(25):
            text = "x" * length
            total = sum(segmentation_probability(text, chunks)
                        for chunks in segmentations(text))
            self.assertAlmostEqual(total, 1.0, places=12, msg=f"length={length}")

    def test_invalid_chunk_lengths_rejected(self):
        with self.assertRaises(ValueError):
            segment_log_probability(("abc",))

    def test_mismatched_text_rejected(self):
        with self.assertRaises(ValueError):
            segmentation_probability("abc", ("a", "bd"))

    def test_empty_input_has_one_empty_path(self):
        self.assertEqual(list(segmentations("")), [()])
        self.assertEqual(segmentation_probability("", ()), 1.0)

    def test_probabilities_are_the_pinned_values(self):
        self.assertAlmostEqual(UNIGRAM_PROB, 17 / 36)
        self.assertAlmostEqual(BIGRAM_PROB, 19 / 36)


if __name__ == "__main__":
    unittest.main()
