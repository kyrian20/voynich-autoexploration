import itertools
import math
import unittest

from research.naibbe_toy_deck_exact import (
    draw_distribution,
    draw_pair_distribution,
    emission_distribution,
    glyph_marginal,
)


def brute_physical_order_oracle(deck, state, pair_to_glyph, rejected, max_attempts):
    """Independent oracle: enumerate unique shuffled class-orderings at each draw."""
    emitted = {}

    def add(key, probability):
        emitted[key] = emitted.get(key, 0.0) + probability

    def draw_one(current, probability, continuation):
        # A fresh physical deck is shuffled only when the previous one is empty.
        available = deck if sum(current) == 0 else current
        cards = tuple(cls for cls, count in enumerate(available) for _ in range(count))
        orders = sorted(set(itertools.permutations(cards)))
        for order in orders:
            cls = order[0]
            after = list(available)
            after[cls] -= 1
            continuation(cls, tuple(after), probability / len(orders))

    def draw_pair(current, probability, continuation):
        def after_first(first, state1, p1):
            draw_one(state1, p1, lambda second, state2, p2:
                     continuation((first, second), state2, p2))
        draw_one(current, probability, after_first)

    def retry(current, attempt, probability):
        def got_pair(pair, after, p):
            glyph = pair_to_glyph[pair]
            if pair not in rejected or attempt == max_attempts:
                add((glyph, after), p)
            else:
                retry(after, attempt + 1, p)
        draw_pair(current, probability, got_pair)

    retry(state, 1, 1.0)
    return emitted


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
        self.assertAlmostEqual(outcomes[((0, 0), (0, 1))], 0.5)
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

    def test_dp_matches_independent_physical_order_enumeration_exhaustively(self):
        # Exhaust every remaining-count state, every rejected-pair subset,
        # and retry caps 1..3 for the two-card physical toy deck.
        pairs = tuple(itertools.product(range(2), repeat=2))
        for state in itertools.product(range(2), repeat=2):
            for mask in range(1 << len(pairs)):
                rejected = frozenset(pair for bit, pair in enumerate(pairs)
                                     if mask & (1 << bit))
                for attempts in (1, 2, 3):
                    expected = brute_physical_order_oracle(
                        self.deck, state, self.pair_to_glyph, rejected, attempts
                    )
                    actual = emission_distribution(
                        state, self.deck, self.pair_to_glyph, rejected, attempts
                    )
                    self.assertEqual(set(actual), set(expected))
                    for key in expected:
                        self.assertAlmostEqual(actual[key], expected[key], places=14,
                                               msg=(state, rejected, attempts, key))
                    self.assertAlmostEqual(sum(actual.values()), 1.0, places=14)

if __name__ == "__main__":
    unittest.main()


class DeckMultiplicityTests(unittest.TestCase):
    """Check that count-state DP matches physical-card permutations beyond 1+1."""

    def _check_deck(self, deck):
        pair_to_glyph = {
            (i, j): f"g{i}{j}"
            for i in range(len(deck))
            for j in range(len(deck))
        }
        pairs = tuple(pair_to_glyph)
        state_ranges = [range(n + 1) for n in deck]
        for state in itertools.product(*state_ranges):
            for mask in range(1 << len(pairs)):
                rejected = frozenset(
                    pair for bit, pair in enumerate(pairs)
                    if mask & (1 << bit)
                )
                for attempts in (1, 2, 3):
                    expected = brute_physical_order_oracle(
                        deck, state, pair_to_glyph, rejected, attempts
                    )
                    actual = emission_distribution(
                        state, deck, pair_to_glyph, rejected, attempts
                    )
                    self.assertEqual(set(actual), set(expected))
                    for key, probability in expected.items():
                        self.assertAlmostEqual(
                            actual[key], probability, places=13,
                            msg=(deck, state, rejected, attempts, key),
                        )
                    self.assertAlmostEqual(sum(actual.values()), 1.0, places=13)

    def test_nonuniform_three_card_deck_matches_physical_orders(self):
        # Repeated physical cards in class 0; tests weighted without-replacement draws.
        self._check_deck((2, 1))

    def test_balanced_four_card_deck_matches_physical_orders(self):
        # Two copies of each class; includes more than one within-deck draw per pair.
        self._check_deck((2, 2))


class PinnedNaibbeCatalogTests(unittest.TestCase):
    """Independent checks against the pinned 5145f526 78-card glyph catalogue."""

    def test_real_catalogue_rejection_partition_and_class_signatures(self):
        import csv
        from pathlib import Path

        source = Path("research/vendor/naibbe-tables-5145f526.csv")
        with source.open(encoding="utf-8-sig", newline="") as handle:
            rows = list(csv.DictReader(handle))

        tables = ("alpha", "beta1", "beta2", "beta3", "gamma1", "gamma2")
        alphabet = tuple(sorted({
            row["code"].rsplit("_", 1)[1]
            for row in rows if row["code"].startswith("prefix_")
        }))
        glyph = {row["code"]: row["glyphs"] for row in rows}
        unigrams = {
            value for code, value in glyph.items()
            if code.startswith("unigram_")
        }
        prefixes = {
            (table, letter): glyph[f"prefix_{table}_{letter}"]
            for table in tables for letter in alphabet
        }
        suffixes = {
            (table, letter): glyph[f"suffix_{table}_{letter}"]
            for table in tables for letter in alphabet
        }

        # This reproduces the upstream ambiguity predicate from the pinned
        # table data, without importing the production inverse implementation.
        bigram_catalog = {}
        for (t1, a), p in prefixes.items():
            for (t2, b), s in suffixes.items():
                bigram_catalog.setdefault(p + s, set()).add((t1, a, t2, b))

        partition = {"accepted": 0, "unigram": 0, "ambiguous": 0, "both": 0}
        signatures = set()
        for t1 in tables:
            for t2 in tables:
                signature = []
                for a in alphabet:
                    for b in alphabet:
                        combined = prefixes[(t1, a)] + suffixes[(t2, b)]
                        is_unigram = combined in unigrams
                        is_ambiguous = len(bigram_catalog[combined]) != 1
                        if is_unigram and is_ambiguous:
                            category = "both"
                        elif is_unigram:
                            category = "unigram"
                        elif is_ambiguous:
                            category = "ambiguous"
                        else:
                            category = "accepted"
                        partition[category] += 1
                        signature.append((combined, category,
                                          len(bigram_catalog[combined])))
                signatures.add(tuple(signature))

        self.assertEqual(len(rows), 414)
        self.assertEqual(len(alphabet), 23)  # J/K/W are normalized upstream.
        self.assertEqual(len(unigrams), 137)
        self.assertEqual(len(prefixes), 138)
        self.assertEqual(len(suffixes), 138)
        self.assertEqual(partition, {
            "accepted": 18711,
            "unigram": 119,
            "ambiguous": 202,
            "both": 12,
        })
        self.assertEqual(sum(partition.values()), 6 * 6 * 23 * 23)
        # All 36 ordered table-class pairs have distinct full response
        # signatures; no two ordered class pairs can be merged losslessly.
        self.assertEqual(len(signatures), 36)
