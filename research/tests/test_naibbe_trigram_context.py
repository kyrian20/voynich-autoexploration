import unittest

from research.naibbe_stateful_inverse import Path, _dedupe_paths, bigram_paths, decode_stream


class TrigramContextTests(unittest.TestCase):
    def test_dedupe_keeps_distinct_two_character_contexts(self):
        state = (3, 2, 1)
        paths = [
            Path(-1.0, state, "abc", "bc"),
            Path(-2.0, state, "xbc", "bc"),
        ]
        kept = _dedupe_paths(paths, ("a", "b", "c"))
        self.assertEqual({p.context for p in kept}, {"bc"})
        self.assertEqual(len(kept), 1)

    def test_decoder_passes_two_character_history_to_language_scorer(self):
        glyph_map = {
            "unigram_alpha_a": "x",
            "unigram_alpha_b": "y",
            "unigram_alpha_c": "z",
        }
        seen = []

        def scorer(previous, next_letter):
            seen.append((previous, next_letter))
            return 0.0

        decoded = decode_stream("xyz", glyph_map, scorer, beam_width=32)
        self.assertIsNotNone(decoded)
        self.assertEqual(seen[:3], [("", "a"), ("a", "b"), ("ab", "c")])

    def test_decoder_accepts_explicit_two_marker_start_context(self):
        glyph_map = {"unigram_alpha_a": "x"}
        seen = []

        def scorer(previous, next_letter):
            seen.append((previous, next_letter))
            return 0.0

        decoded = decode_stream(
            "x", glyph_map, scorer, beam_width=8, initial_context="^^"
        )
        self.assertIsNotNone(decoded)
        self.assertEqual(seen[0], ("^^", "a"))

    def test_dedupe_does_not_merge_different_contexts(self):
        state = (3, 2, 1)
        paths = [
            Path(-1.0, state, "abc", "ab"),
            Path(-1.1, state, "xbc", "xb"),
        ]
        kept = _dedupe_paths(paths, ("a", "b", "c"))
        self.assertEqual({p.context for p in kept}, {"ab", "xb"})
        self.assertEqual(len(kept), 2)

    def test_unavailable_rejected_class_pair_is_skipped(self):
        initial = {
            "alpha": 2, "beta1": 2, "beta2": 2,
            "beta3": 2, "gamma1": 2, "gamma2": 2,
        }
        state = dict(initial)
        state["gamma2"] = 0
        paths = bigram_paths(
            state, ("alpha", "beta1"), [("alpha", "gamma2")],
            initial=initial, retry_cap=1, beam_width=8,
        )
        self.assertEqual({retry_count for _, _, retry_count in paths}, {0})

    def test_unavailable_accepted_class_pair_returns_no_path(self):
        initial = {
            "alpha": 2, "beta1": 2, "beta2": 2,
            "beta3": 2, "gamma1": 2, "gamma2": 2,
        }
        state = dict(initial)
        state["gamma2"] = 0
        paths = bigram_paths(
            state, ("alpha", "gamma2"), [],
            initial=initial, retry_cap=1, beam_width=8,
        )
        self.assertEqual(paths, [])


    def test_rejected_pairs_generator_is_not_consumed_during_validation(self):
        initial = {
            "alpha": 2, "beta1": 2, "beta2": 2,
            "beta3": 2, "gamma1": 2, "gamma2": 2,
        }
        state = dict(initial)
        state["gamma2"] = 0
        rejected = ((pair for pair in [("alpha", "gamma2")]))
        paths = bigram_paths(
            state, ("alpha", "beta1"), rejected,
            initial=initial, retry_cap=1, beam_width=8,
        )
        self.assertEqual({retry_count for _, _, retry_count in paths}, {0})

    def test_unavailable_unigram_candidate_is_skipped(self):
        glyph_map = {
            "unigram_alpha_a": "x",
            "unigram_beta2_b": "x",
        }
        initial = {
            "alpha": 1, "beta1": 1, "beta2": 0,
            "beta3": 1, "gamma1": 1, "gamma2": 1,
        }
        decoded = decode_stream("x", glyph_map, initial=initial, retry_cap=0)
        self.assertIsNotNone(decoded)
        self.assertEqual(decoded.text, "a")


if __name__ == "__main__":
    unittest.main()
