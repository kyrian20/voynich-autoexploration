"""Regression tests for the pinned Naibbe per-line deck reset."""
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "research"))
from naibbe_stateful_inverse import decode_lines, decode_stream, TABLES


def toy_glyph_map():
    mapping = {}
    for table in TABLES:
        for letter in "ab":
            mapping[f"unigram_{table}_{letter}"] = f"U:{table}:{letter}"
            mapping[f"prefix_{table}_{letter}"] = f"P:{table}:{letter}"
            mapping[f"suffix_{table}_{letter}"] = f"S:{table}:{letter}"
    return mapping


class PerLineDeckResetTests(unittest.TestCase):
    def setUp(self):
        self.mapping = toy_glyph_map()
        # Two physical alpha cards: one is consumed by each independently
        # encrypted input line. Other classes are present in the toy mapping
        # but absent from this deliberately minimal deck.
        self.initial = {
            "alpha": 2, "beta1": 0, "beta2": 0,
            "beta3": 0, "gamma1": 0, "gamma2": 0,
        }
        self.glyph = self.mapping["unigram_alpha_a"]

    def test_each_line_starts_from_a_fresh_deck(self):
        decoded = decode_lines(
            [self.glyph, self.glyph], self.mapping,
            initial=self.initial, beam_width=16,
        )
        self.assertEqual(len(decoded), 2)
        self.assertTrue(all(path is not None for path in decoded))
        self.assertEqual([path.text for path in decoded], ["a", "a"])
        self.assertEqual([path.state for path in decoded],
                         [(1, 0, 0, 0, 0, 0)] * 2)

    def test_continuous_stream_is_not_equivalent_to_two_lines(self):
        decoded = decode_stream(
            self.glyph + self.glyph, self.mapping,
            initial=self.initial, beam_width=16,
        )
        self.assertIsNotNone(decoded)
        self.assertEqual(decoded.text, "aa")
        self.assertEqual(decoded.state, (0, 0, 0, 0, 0, 0))

    def test_empty_line_is_a_line_local_empty_result(self):
        decoded = decode_lines(
            ["", self.glyph], self.mapping,
            initial=self.initial, beam_width=16,
        )
        self.assertIsNotNone(decoded[0])
        self.assertEqual(decoded[0].text, "")
        self.assertIsNotNone(decoded[1])
        self.assertEqual(decoded[1].state, (1, 0, 0, 0, 0, 0))


if __name__ == "__main__":
    unittest.main()
