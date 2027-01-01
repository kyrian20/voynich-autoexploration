"""Exhaustive tiny-deck oracle for Naibbe inverse transitions.

Enumerates every remaining state of a two-class toy deck, every ordered
accepted pair, and every single rejected pair. The oracle draws individual
cards sequentially and applies the upstream reset-on-empty rule. It checks
probabilities and resulting states independently of bigram_paths.
"""
import itertools
import math
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "research"))
from naibbe_stateful_inverse import (
    bigram_paths, respacing_chunk_logprob,
)


def oracle_draw(state, initial, cls):
    current = dict(initial) if sum(state.values()) == 0 else dict(state)
    total = sum(current.values())
    if current.get(cls, 0) <= 0:
        return None
    probability = current[cls] / total
    current[cls] -= 1
    return current, probability


def oracle_pairs(state, initial, pairs):
    probability = 1.0
    current = dict(state)
    for first, second in pairs:
        for cls in (first, second):
            result = oracle_draw(current, initial, cls)
            if result is None:
                return None
            current, p = result
            probability *= p
    return current, probability


class TinyDeckExhaustiveTests(unittest.TestCase):
    def test_all_toy_states_and_pair_classes_match_card_level_oracle(self):
        initial = {"A": 1, "B": 1}
        for remaining_a in range(initial["A"] + 1):
            for remaining_b in range(initial["B"] + 1):
                state = {"A": remaining_a, "B": remaining_b}
                for accepted in itertools.product(initial, repeat=2):
                    for rejected in itertools.product(initial, repeat=2):
                        if rejected == accepted:
                            continue
                        for retry_count in range(3):
                            expected = oracle_pairs(
                                state, initial,
                                [rejected] * retry_count + [accepted],
                            )
                            actual = bigram_paths(
                                state, accepted, [rejected],
                                initial=initial, retry_cap=retry_count,
                                beam_width=32,
                            )
                            matches = [
                                (post, math.exp(score))
                                for post, score, retries in actual
                                if retries == retry_count
                            ]
                            if expected is None:
                                self.assertEqual(matches, [])
                            else:
                                self.assertEqual(len(matches), 1)
                                self.assertEqual(matches[0][0], expected[0])
                                self.assertAlmostEqual(matches[0][1], expected[1])

    def test_respacing_probabilities_and_forced_terminal_singleton(self):
        self.assertAlmostEqual(
            math.exp(respacing_chunk_logprob(1)), 17 / 36
        )
        self.assertAlmostEqual(
            math.exp(respacing_chunk_logprob(2)), 19 / 36
        )
        self.assertEqual(respacing_chunk_logprob(1, terminal=True), 0.0)
        with self.assertRaises(ValueError):
            respacing_chunk_logprob(2, terminal=True)

    def test_probability_mass_of_nonterminal_chunk_choice_is_one(self):
        mass = (
            math.exp(respacing_chunk_logprob(1))
            + math.exp(respacing_chunk_logprob(2))
        )
        self.assertAlmostEqual(mass, 1.0)


if __name__ == "__main__":
    unittest.main(verbosity=2)
