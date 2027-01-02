import math
import unittest

from research.naibbe_respacing_exact import (
    enumerate_segmentations,
    segmentation_log_probability,
)


class ExactRespacingTests(unittest.TestCase):
    def test_probability_mass_normalizes_for_lengths_1_to_12(self):
        for length in range(1, 13):
            with self.subTest(length=length):
                paths = list(enumerate_segmentations(length))
                self.assertAlmostEqual(sum(p for _, p in paths), 1.0, places=14)
                self.assertEqual(len({chunks for chunks, _ in paths}), len(paths))

    def test_forced_final_singleton_has_probability_one(self):
        paths = dict(enumerate_segmentations(2))
        self.assertAlmostEqual(paths[(1, 1)], 17 / 36)
        self.assertAlmostEqual(paths[(2,)], 19 / 36)

        paths = dict(enumerate_segmentations(3))
        self.assertAlmostEqual(paths[(1, 1, 1)], (17 / 36) ** 2)
        self.assertAlmostEqual(paths[(1, 2)], (17 / 36) * (19 / 36))
        self.assertAlmostEqual(paths[(2, 1)], 19 / 36)

    def test_log_score_matches_enumerated_probability(self):
        for length in range(1, 13):
            for chunks, probability in enumerate_segmentations(length):
                with self.subTest(length=length, chunks=chunks):
                    score = segmentation_log_probability(chunks, length)
                    self.assertAlmostEqual(math.exp(score), probability, places=14)

    def test_invalid_segmentations_are_rejected(self):
        invalid = [
            ((2,), 1),       # chunk longer than plaintext
            ((1,), 2),       # leaves one unconsumed character
            ((1, 2), 2),     # chunk exceeds remainder
            ((2, 1, 1), 3),  # extra chunks after full consumption
            ((3,), 3),       # unsupported chunk size
            ((), 1),         # empty segmentation
        ]
        for chunks, length in invalid:
            with self.subTest(chunks=chunks, length=length):
                with self.assertRaises(ValueError):
                    segmentation_log_probability(chunks, length)


if __name__ == "__main__":
    unittest.main()
