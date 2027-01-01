import itertools
import math
import unittest

from research.naibbe_toy_deck_exact import (
    draw_distribution,
    draw_pair_distribution,
    emission_distribution,
    glyph_marginal,
)


class ExactToyDeckTests(unittest.TestCase):
    def setUp(self):
        self.deck = (1, 1)
        self.pair_to_glyph = {
            (0, 0): "aa", (0, 1): "ab",
            (1, 0): "ba", (1, 1): "bb",
        }

    def test_draw_probability_normalizes_for_every_toy_state(self):
        for state in itertools.product(range(2), repeat=2):
            outcomes = draw_distribution(state, self.deck)
            self.assertAlmostEqual(sum(outcomes.values()), 1.0, places=14)

    def test_two_draws_recycle_between_attempts(self):
        # A two-card deck is exhausted by the first card pair. Each attempt
        # therefore starts with a fresh permutation; ordered pairs are equiprobable.
        outcomes = draw_pair_distribution((1, 1), self.deck)
        self.assertEqual(len(outcomes), 2)
        self.assertAlmostEqual(sum(outcomes.values()), 1.0, places=14)
        self.assertAlmostEqual(outcomes[((0, 1), (0, 0))], 0.5)
        self.assertAlmostEqual(outcomes[((1, 0), (0, 0))], 0.5)

    def test_exact_retry_marginal_and_last_rejected_fallback(self):
        rejected = frozenset({(0, 1)})
        result = emission_distribution(
            (1, 1), self.deck, self.pair_to_glyph, rejected, max_attempts=2
        )
        marginal = glyph_marginal(result)
        # First attempt accepts ba with 1/2. If ab is rejected (1/2),
        # second attempt accepts ba (1/2) or falls back to ab (1/2).
        self.assertAlmostEqual(marginal["ba"], 0.75, places=14)
        self.assertAlmostEqual(marginal["ab"], 0.25, places=14)
        self.assertAlmostEqual(sum(marginal.values()), 1.0, places=14)

    def test_initial_one_card_left_recycles_between_prefix_and_suffix(self):
        # The first draw must consume the last old-deck card (class 0);
        # the second draw must come from a newly shuffled deck.
        outcomes = draw_pair_distribution((1, 0), self.deck)
        self.assertEqual(
            {pair for pair, _state in outcomes},
            {(0, 0), (0, 1)},
        )
        self.assertAlmostEqual(outcomes[((0, 0), (0, 0))], 0.5)
        self.assertAlmostEqual(outcomes[((0, 1), (1, 0))], 0.5)

    def test_retries_sum_over_histories_not_only_best_path(self):
        rejected = frozenset({(0, 1)})
        result = emission_distribution(
            (1, 1), self.deck, self.pair_to_glyph, rejected, max_attempts=3
        )
        marginal = glyph_marginal(result)
        # Success is ba unless all three independent attempts are ab.
        self.assertAlmostEqual(marginal["ab"], 1 / 8, places=14)
        self.assertAlmostEqual(marginal["ba"], 7 / 8, places=14)

    def test_invalid_pair_catalog_and_attempt_limit_are_rejected(self):
        with self.assertRaises(ValueError):
            emission_distribution((1, 1), self.deck, {(0, 1): "ab"},
                                  frozenset(), 2)
        with self.assertRaises(ValueError):
            emission_distribution((1, 1), self.deck, self.pair_to_glyph,
                                  frozenset(), 0)


if __name__ == "__main__":
    unittest.main()
