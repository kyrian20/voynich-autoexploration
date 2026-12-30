import math
import inspect
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "research"))
from naibbe_stateful_inverse import (
    MAX_BIGRAM_RETRIES, MAX_SUCCESSFUL_REJECTIONS,
    bigram_paths, build_catalog, decode_lines, decode_stream, draw_pair, load_glyph_map,
    respacing_chunk_logprob, RESPACING_UNIGRAM_PROB, RESPACING_BIGRAM_PROB,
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

    def test_impossible_rejected_card_pairs_are_skipped(self):
        initial = {"A": 1, "B": 1}
        state = {"A": 0, "B": 1}
        paths = bigram_paths(
            state, ("B", "A"), [("A", "A"), ("A", "B")],
            initial=initial, retry_cap=1, beam_width=8,
        )
        self.assertTrue(paths)
        self.assertTrue(all(score <= 0 for _, score, _ in paths))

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

    def test_pinned_table_bigram_roundtrip_with_known_deck_composition(self):
        glyph_map = load_glyph_map(
            ROOT / "research/vendor/naibbe-tables-5145f526.csv"
        )
        unigrams, accepted, _, _, _ = build_catalog(glyph_map)
        unigram_glyphs = set(unigrams)
        chosen = None
        for glyph, candidate in accepted.items():
            # Exclude strings that can also be segmented as two unigrams.
            if any(
                glyph[:i] in unigram_glyphs and glyph[i:] in unigram_glyphs
                for i in range(1, len(glyph))
            ):
                continue
            chosen = (glyph, candidate)
            break
        self.assertIsNotNone(chosen, "pinned mapping needs a uniquely segmented bigram")
        glyph, candidate = chosen
        initial = {table: 0 for table in CLASSES}
        initial[candidate.first_table] += 1
        initial[candidate.second_table] += 1
        result = decode_stream(
            glyph, glyph_map, initial=initial, retry_cap=0, beam_width=64
        )
        self.assertIsNotNone(result)
        self.assertEqual(result.text, candidate.first_letter + candidate.second_letter)
        self.assertEqual(result.glyph_tokens, (glyph,))

    def test_impossible_unigram_card_class_is_skipped(self):
        glyph_map = {}
        for table_index, table in enumerate(CLASSES):
            for letter_index, letter in enumerate(("a", "b")):
                glyph_map[f"unigram_{table}_{letter}"] = f"U{table_index}{letter_index}"
                glyph_map[f"prefix_{table}_{letter}"] = f"P{table_index}{letter_index}"
                glyph_map[f"suffix_{table}_{letter}"] = f"S{table_index}{letter_index}"
        initial = {table: 1 for table in CLASSES}
        initial["beta1"] = 0
        # U10 is emitted only by a beta1 unigram, but that class has no cards.
        result = decode_stream("U10", glyph_map, initial=initial, retry_cap=0)
        self.assertIsNone(result)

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

    def test_upstream_retry_limit_counts_total_attempts(self):
        self.assertEqual(MAX_BIGRAM_RETRIES, 10_000)
        self.assertEqual(MAX_SUCCESSFUL_REJECTIONS, 9_999)
        self.assertEqual(inspect.signature(bigram_paths).parameters['retry_cap'].default, 9_999)

    def test_respacing_chunk_probabilities_and_terminal_singleton(self):
        self.assertAlmostEqual(math.exp(respacing_chunk_logprob(1)), 17 / 36)
        self.assertAlmostEqual(math.exp(respacing_chunk_logprob(2)), 19 / 36)
        self.assertEqual(respacing_chunk_logprob(1, terminal=True), 0.0)
        with self.assertRaises(ValueError):
            respacing_chunk_logprob(2, terminal=True)

    def test_respacing_segmentations_normalize_for_short_strings(self):
        # Forward-respacing probability mass over every segmentation is one.
        for length in range(1, 10):
            mass = [0.0] * (length + 1)
            mass[0] = 1.0
            for offset in range(length):
                if offset == length - 1:
                    mass[offset + 1] += mass[offset]
                else:
                    mass[offset + 1] += mass[offset] * RESPACING_UNIGRAM_PROB
                    mass[offset + 2] += mass[offset] * RESPACING_BIGRAM_PROB
            self.assertAlmostEqual(mass[length], 1.0, places=12)

    def test_decoder_does_not_penalize_forced_terminal_singleton(self):
        glyph_map = {}
        for table_index, table in enumerate(CLASSES):
            for letter_index, letter in enumerate(("a", "b")):
                glyph_map[f"unigram_{table}_{letter}"] = f"U{table_index}{letter_index}"
                glyph_map[f"prefix_{table}_{letter}"] = f"P{table_index}{letter_index}"
                glyph_map[f"suffix_{table}_{letter}"] = f"S{table_index}{letter_index}"
        initial = {table: 1 for table in CLASSES}
        result = decode_stream("U00", glyph_map, initial=initial, retry_cap=0)
        self.assertIsNotNone(result)
        self.assertEqual(result.text, "a")
        # One card from a six-card toy deck has probability 1/6; the final
        # singleton is forced and therefore contributes no 17/36 penalty.
        self.assertAlmostEqual(result.score, math.log(1 / 6))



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
        self.assertIsNone(decode_stream(
            "uaua", glyph_map, initial=initial,
            retry_cap=0, beam_width=8,
        ))

    def test_empty_stream_returns_empty_path(self):
        result = decode_stream("", {}, initial={"A": 1}, retry_cap=0)
        self.assertIsNotNone(result)
        self.assertEqual(result.text, "")


    def test_beam_search_matches_independent_exhaustive_retry_enumeration(self):
        # Independent recursive oracle: enumerate every ordered rejected-pair
        # sequence, without using the production frontier/pruning helpers.
        initial = {"A": 2, "B": 2, "C": 1}
        accepted = ("B", "A")
        rejected = (("A", "B"), ("C", "A"), ("B", "C"))
        retry_cap = 3

        def oracle(state, retries, score, output):
            # Local draw implementation, intentionally separate from draw().
            def one_draw(current, table):
                current = dict(initial) if sum(current.values()) == 0 else dict(current)
                total = sum(current.values())
                if current.get(table, 0) == 0:
                    return None
                probability = current[table] / total
                current[table] -= 1
                return current, math.log(probability)

            def pair_draw(current, pair):
                first = one_draw(current, pair[0])
                if first is None:
                    return None
                second = one_draw(first[0], pair[1])
                if second is None:
                    return None
                return second[0], first[1] + second[1]

            success = pair_draw(state, accepted)
            if success is not None:
                output.append((success[0], score + success[1], retries))
            if retries == retry_cap:
                return
            for pair in rejected:
                failed = pair_draw(state, pair)
                if failed is not None:
                    oracle(failed[0], retries + 1, score + failed[1], output)

        expected = []
        oracle(initial, 0, 0.0, expected)
        # bigram_paths is a Viterbi search: paths reaching the same remaining
        # deck state at the same retry depth are future-equivalent. The
        # production frontier keeps only the highest-scoring such path.
        # Apply that mathematical equivalence to the independent exhaustive
        # enumeration before comparing; raw path multiplicity is not output.
        expected_best_by_state = {}
        for state, score, retries in expected:
            key = (tuple(state[name] for name in initial), retries)
            previous = expected_best_by_state.get(key)
            if previous is None or score > previous[1]:
                expected_best_by_state[key] = (state, score, retries)
        expected_best = sorted(
            expected_best_by_state.values(), key=lambda item: item[1], reverse=True
        )
        actual = bigram_paths(
            initial, accepted, rejected, initial=initial,
            retry_cap=retry_cap, beam_width=100000,
        )
        self.assertEqual(len(actual), len(expected_best))
        actual_by_state = {
            (tuple(state[name] for name in initial), retries): (state, score, retries)
            for state, score, retries in actual
        }
        expected_by_state = {
            (tuple(state[name] for name in initial), retries): (state, score, retries)
            for state, score, retries in expected_best
        }
        self.assertEqual(set(actual_by_state), set(expected_by_state))
        for key, expected_item in expected_by_state.items():
            actual_item = actual_by_state[key]
            self.assertEqual(actual_item[0], expected_item[0])
            self.assertEqual(actual_item[2], expected_item[2])
            self.assertAlmostEqual(actual_item[1], expected_item[1], places=12)



if __name__ == "__main__":
    unittest.main(verbosity=2)
