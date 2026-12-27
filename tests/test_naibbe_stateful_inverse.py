import math
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "research"))
from naibbe_stateful_inverse import (
    bigram_paths, build_catalog, decode_lines, decode_stream, draw_pair, load_glyph_map,
)

CLASSES = ("alpha", "beta1", "beta2", "beta3", "gamma1", "gamma2")


class StatefulInverseTests(unittest.TestCase):
    def test_rejected_attempt_consumes_two_cards_before_accepted_pair(self):
        initial = {"A": 1, "B": 1}
        paths = bigram_paths(
            initial, ("B", "A"), [("A", "B")],
            initial=initial, retry_cap=1, beam_width=8,
        )
        retries = {retry_count for _, _, retry_count in paths}
        self.assertEqual(retries, {0, 1})
        direct = next(score for _, score, count in paths if count == 0)
        retried = next(score for _, score, count in paths if count == 1)
        self.assertAlmostEqual(direct, math.log(0.5))
        self.assertAlmostEqual(retried, math.log(0.25))

    def test_deck_recycles_between_prefix_and_suffix_draws(self):
        initial = {"A": 1, "B": 1}
        state = {"A": 1, "B": 0}
        post, score = draw_pair(state, "A", "B", initial)
        self.assertEqual(post, {"A": 1, "B": 0})
        self.assertAlmostEqual(score, math.log(0.5))

    def test_retry_cap_zero_has_only_direct_success(self):
        initial = {"A": 1, "B": 1}
        paths = bigram_paths(
            initial, ("B", "A"), [("A", "B")],
            initial=initial, retry_cap=0, beam_width=8,
        )
        self.assertEqual([item[2] for item in paths], [0])

    def test_glyph_stream_parser_recovers_two_letter_bigram(self):
        glyph_map = {}
        for table_index, table in enumerate(CLASSES):
            for letter_index, letter in enumerate(("a", "b")):
                glyph_map[f"unigram_{table}_{letter}"] = f"U{table_index}{letter_index}"
                glyph_map[f"prefix_{table}_{letter}"] = f"P{table_index}{letter_index}"
                glyph_map[f"suffix_{table}_{letter}"] = f"S{table_index}{letter_index}"

        _, accepted, _, _, _ = build_catalog(glyph_map)
        target = next(
            glyph for glyph, candidate in accepted.items()
            if candidate.first_table == "alpha"
            and candidate.second_table == "beta1"
            and candidate.first_letter == "a"
            and candidate.second_letter == "b"
        )
        initial = {table: 2 for table in CLASSES}
        result = decode_stream(
            target, glyph_map, initial=initial, retry_cap=0, beam_width=32
        )
        self.assertIsNotNone(result)
        self.assertEqual(result.text, "ab")
        self.assertEqual(result.glyph_tokens, (target,))
        noisy = target[:2] + " " + target[2:]
        noisy_result = decode_stream(
            noisy, glyph_map, initial=initial, retry_cap=0, beam_width=32
        )
        self.assertEqual(noisy_result.text, "ab")

    def test_pinned_mapping_acceptance_matches_unique_pair_rule(self):
        glyph_map = load_glyph_map(
            ROOT / "research/vendor/naibbe-tables-5145f526.csv"
        )
        unigrams, accepted, _, unigram_glyphs, catalog = build_catalog(glyph_map)
        self.assertTrue(unigrams)
        self.assertTrue(accepted)
        for glyph in accepted:
            self.assertNotIn(glyph, unigram_glyphs)
            self.assertEqual(len(catalog[glyph]), 1)


    def test_two_rejected_attempts_recycle_deck_before_success(self):
        initial = {"A": 1, "B": 1}
        paths = bigram_paths(
            initial, ("B", "A"), [("A", "B")],
            initial=initial, retry_cap=2, beam_width=8,
        )
        retried_twice = [
            (state, score) for state, score, retries in paths if retries == 2
        ]
        self.assertTrue(retried_twice)
        state, score = retried_twice[0]
        self.assertEqual(state, {"A": 0, "B": 0})
        self.assertAlmostEqual(score, math.log(0.125))


    def test_decode_lines_resets_deck_for_each_input_line(self):
        glyph_map = {}
        for table_index, table in enumerate(CLASSES):
            for letter_index, letter in enumerate(("a", "b")):
                glyph_map[f"unigram_{table}_{letter}"] = f"U{table_index}{letter_index}"
                glyph_map[f"prefix_{table}_{letter}"] = f"P{table_index}{letter_index}"
                glyph_map[f"suffix_{table}_{letter}"] = f"S{table_index}{letter_index}"

        _, accepted, _, _, _ = build_catalog(glyph_map)
        target = next(
            glyph for glyph, candidate in accepted.items()
            if candidate.first_table == "alpha"
            and candidate.second_table == "beta1"
            and candidate.first_letter == "a"
            and candidate.second_letter == "b"
        )
        initial = {table: 2 for table in CLASSES}
        results = decode_lines(
            [target, target], glyph_map, initial=initial,
            retry_cap=0, beam_width=32,
        )
        self.assertEqual(len(results), 2)
        self.assertTrue(all(result is not None for result in results))
        self.assertEqual([result.text for result in results], ["ab", "ab"])
        self.assertEqual(results[0].state, results[1].state)
        self.assertEqual(results[0].score, results[1].score)


    def test_line_decoder_resets_deck_where_continuous_stream_cannot(self):
        glyph_map = {
            "unigram_alpha_a": "ua",
            "unigram_beta1_b": "ub",
        }
        initial = {table: 0 for table in CLASSES}
        initial["alpha"] = 1
        initial["beta1"] = 1
        line_results = decode_lines(
            ["ua", "ua"], glyph_map, initial=initial,
            retry_cap=0, beam_width=8,
        )
        self.assertEqual([result.text for result in line_results], ["a", "a"])
        # A single continuous stream depletes alpha on line one. The second
        # alpha draw is impossible while beta1 remains, so the low-level
        # decoder currently signals that impossible draw with ValueError.
        with self.assertRaisesRegex(ValueError, "deck class unavailable: alpha"):
            decode_stream(
                "uaua", glyph_map, initial=initial,
                retry_cap=0, beam_width=8,
            )

    def test_unavailable_unigram_candidate_does_not_abort_valid_alternative(self):
        glyph_map = {
            "unigram_alpha_a": "u",
            "unigram_beta1_b": "u",
        }
        initial = {table: 0 for table in CLASSES}
        initial["beta1"] = 1
        result = decode_stream(
            "u", glyph_map, initial=initial, retry_cap=0, beam_width=8
        )
        self.assertIsNotNone(result)
        self.assertEqual(result.text, "b")

    def test_empty_stream_returns_empty_path(self):
        result = decode_stream("", {}, initial={"A": 1}, retry_cap=0)
        self.assertIsNotNone(result)
        self.assertEqual(result.text, "")


if __name__ == "__main__":
    unittest.main(verbosity=2)
