import random
import unittest
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / 'research'))
from naibbe_uniform_paths import count_paths, sample_uniform_path


class UniformPathTests(unittest.TestCase):
    def setUp(self):
        self.inverse = {"a": "A", "b": "B", "ab": "C"}

    def test_counts_complete_segmentations(self):
        self.assertEqual(count_paths("ab", self.inverse), 2)
        self.assertEqual(count_paths("z", self.inverse), 0)

    def test_sampler_returns_only_complete_paths(self):
        for seed in range(100):
            result = sample_uniform_path("ab", self.inverse, random.Random(seed))
            self.assertIn(result, {"AB", "C"})

    def test_sampler_is_reproducible(self):
        a = sample_uniform_path("ab", self.inverse, random.Random(2706))
        b = sample_uniform_path("ab", self.inverse, random.Random(2706))
        self.assertEqual(a, b)

    def test_uniformity_over_complete_paths(self):
        # Two complete paths: A|B and C. Across independent seeded draws,
        # the count of C should be close to one half.
        c_count = sum(
            sample_uniform_path("ab", self.inverse, random.Random(seed)) == "C"
            for seed in range(1000)
        )
        self.assertGreater(c_count, 430)
        self.assertLess(c_count, 570)


if __name__ == "__main__":
    unittest.main()
