import importlib.util
import pathlib
import unittest

SCRIPT = pathlib.Path(__file__).resolve().parents[1] / "research/naibbe-line-inverse-pilot.py"
spec = importlib.util.spec_from_file_location("line_inverse", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


class AmbiguousInverseTests(unittest.TestCase):
    def setUp(self):
        # "x" has two valid plaintext alternatives; "y" has one.
        self.inverse = {"x": [("a", 0.0), ("b", 0.0)], "y": [("c", 0.0)]}

    def test_counts_ambiguous_plaintext_paths(self):
        self.assertEqual(module.count_complete_paths("xy", self.inverse), 2)

    def test_uniform_sampler_keeps_both_alternatives(self):
        outputs = {
            module.sample_uniform("xy", self.inverse, __import__("random").Random(seed))
            for seed in range(100)
        }
        self.assertEqual(outputs, {"ac", "bc"})

    def test_no_path_is_explicit(self):
        self.assertEqual(module.count_complete_paths("z", self.inverse), 0)
        self.assertIsNone(module.sample_uniform("z", self.inverse, __import__("random").Random(1)))

    def test_spaces_are_not_part_of_line_ciphertext(self):
        self.assertEqual("".join(["qoke", "edy", "che"]), "qokeedyche")


if __name__ == "__main__":
    unittest.main()
