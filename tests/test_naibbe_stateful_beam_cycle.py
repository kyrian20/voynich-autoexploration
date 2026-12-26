"""Regression tests for stateful Naibbe beam behavior across a full 78-card cycle."""
import pathlib
import sys
import unittest

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "research"))
from naibbe_stateful_beam import infer
from naibbe_stateful_deck import INITIAL

def flat(_previous, _next):
    return 0.0

class FullCycleBeamTests(unittest.TestCase):
    def test_beam_survives_exact_deck_exhaustion_and_reshuffle(self):
        sequence = []
        for cls, count in INITIAL.items():
            sequence.extend([cls] * count)
        self.assertEqual(len(sequence), 78)
        sequence.append("alpha")
        rows = [[{"deck_class": cls, "plaintext": "x"}] for cls in sequence]
        result = infer(rows, flat, beam_width=4)
        self.assertIsNotNone(result)
        self.assertEqual(len(result.text), 79)

    def test_impossible_candidate_after_depletion_is_not_silently_accepted(self):
        sequence = []
        for cls, count in INITIAL.items():
            sequence.extend([cls] * count)
        sequence.extend(["alpha"] * 29)
        rows = [[{"deck_class": cls, "plaintext": "x"}] for cls in sequence]
        result = infer(rows, flat, beam_width=4)
        self.assertIsNone(result)

    def test_unavailable_candidate_does_not_kill_an_available_alternative(self):
        sequence = []
        for cls, count in INITIAL.items():
            sequence.extend([cls] * count)
        rows = [[{"deck_class": cls, "plaintext": "x"}] for cls in sequence]
        rows.append([
            {"deck_class": "beta1", "plaintext": "impossible"},
            {"deck_class": "alpha", "plaintext": "valid"},
        ])
        result = infer(rows, flat, beam_width=4)
        self.assertIsNotNone(result)
        self.assertEqual(result.text[-5:], "valid")

    def test_empty_input_has_empty_best_path(self):
        result = infer([], flat, beam_width=4)
        self.assertIsNotNone(result)
        self.assertEqual(result.text, "")

if __name__ == "__main__":
    unittest.main()
