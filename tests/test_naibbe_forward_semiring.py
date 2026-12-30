import math
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "research"))
from naibbe_forward_semiring import (
    forward_layer, forward_layer_with_outputs, logsumexp, merge_log_masses,
)


class ForwardSemiringTests(unittest.TestCase):
    def test_logsumexp_matches_direct_sum(self):
        values = (math.log(0.2), math.log(0.3), math.log(0.5))
        self.assertAlmostEqual(logsumexp(values), 0.0, places=14)

    def test_logsumexp_handles_empty_and_negative_infinity(self):
        self.assertEqual(logsumexp(()), -math.inf)
        self.assertEqual(logsumexp((-math.inf, -math.inf)), -math.inf)

    def test_logsumexp_is_stable_for_extreme_values(self):
        value = logsumexp((1000.0, 1000.0))
        self.assertAlmostEqual(value, 1000.0 + math.log(2.0), places=12)

    def test_convergent_paths_are_summed_not_maxed(self):
        result = forward_layer(
            {"start": 0.0},
            (("start", "joined", math.log(0.2)),
             ("start", "joined", math.log(0.3))),
        )
        self.assertAlmostEqual(result["joined"], math.log(0.5), places=14)

    def test_multiple_sources_merge_into_same_destination(self):
        result = forward_layer(
            {"left": math.log(0.2), "right": math.log(0.3)},
            (("left", "end", math.log(0.5)),
             ("right", "end", math.log(0.5))),
        )
        self.assertAlmostEqual(result["end"], math.log(0.25), places=14)

    def test_missing_sources_are_ignored(self):
        self.assertEqual(
            forward_layer({"known": 0.0},
                          (("missing", "end", 0.0),)),
            {},
        )

    def test_nan_weights_are_rejected(self):
        with self.assertRaises(ValueError):
            logsumexp((0.0, math.nan))
        with self.assertRaises(ValueError):
            forward_layer({"s": 0.0}, (("s", "t", math.nan),))

    def test_merge_log_masses_preserves_separate_states(self):
        result = merge_log_masses({"a": (math.log(0.1), math.log(0.2)),
                                   "b": (math.log(0.7),)})
        self.assertAlmostEqual(math.exp(result["a"]), 0.3)
        self.assertAlmostEqual(math.exp(result["b"]), 0.7)


    def test_layered_forward_matches_independent_full_path_enumeration(self):
        # Tiny acyclic graph: two different histories converge on "x", then
        # branch again. The oracle below enumerates complete paths without
        # calling any forward-semiring helper.
        layers = [
            (("s", "a", 0.25), ("s", "b", 0.75)),
            (("a", "x", 0.4), ("b", "x", 0.2),
             ("b", "y", 0.8)),
            (("x", "z", 0.5), ("x", "w", 0.5),
             ("y", "z", 1.0)),
        ]

        def enumerate_paths(node, depth, probability):
            if depth == len(layers):
                return [(node, probability)]
            outcomes = []
            for source, target, weight in layers[depth]:
                if source == node:
                    outcomes.extend(enumerate_paths(
                        target, depth + 1, probability * weight
                    ))
            return outcomes

        oracle = {}
        for terminal, probability in enumerate_paths("s", 0, 1.0):
            oracle[terminal] = oracle.get(terminal, 0.0) + probability

        masses = {"s": 0.0}
        for layer in layers:
            edges = tuple((source, target, math.log(weight))
                          for source, target, weight in layer)
            masses = forward_layer(masses, edges)
        actual = {state: math.exp(log_mass)
                  for state, log_mass in masses.items()}
        self.assertEqual(set(actual), set(oracle))
        for state in oracle:
            self.assertAlmostEqual(actual[state], oracle[state], places=14)
        # This graph is intentionally sub-stochastic: the a -> x edge
        # carries 0.4 mass, so 0.15 of the initial mass has no outgoing
        # transition. Compare against the enumerated oracle, not 1.0.
        self.assertAlmostEqual(
            sum(actual.values()), sum(oracle.values()), places=14
        )


    def test_tiny_finite_deck_forward_matches_physical_draw_enumeration(self):
        # A two-class deck with two physical cards: A and B. Draws are
        # without replacement; exhaustion causes an immediate fresh shuffle.
        # The state is the remaining class-count tuple (A, B).
        initial = (1, 1)

        def physical_draws(state):
            current = initial if sum(state) == 0 else state
            total = sum(current)
            outcomes = []
            for index, count in enumerate(current):
                if count:
                    post = list(current)
                    post[index] -= 1
                    outcomes.append((tuple(post), count / total))
            return outcomes

        def brute_force(state, depth):
            if depth == 0:
                return {state: 1.0}
            result = {}
            for post, probability in physical_draws(state):
                for terminal, tail_probability in brute_force(post, depth - 1).items():
                    result[terminal] = result.get(terminal, 0.0) + probability * tail_probability
            return result

        # Independently build the same one-draw transition graph for the
        # forward routine, retaining each distinct count-state edge.
        states = {initial}
        layers = []
        frontier = {initial}
        for _ in range(4):
            edges = []
            next_states = set()
            for state in frontier:
                for post, probability in physical_draws(state):
                    edges.append((state, post, math.log(probability)))
                    next_states.add(post)
            layers.append(tuple(edges))
            frontier = next_states
            states.update(frontier)

        masses = {initial: 0.0}
        for edges in layers:
            masses = forward_layer(masses, edges)
        actual = {state: math.exp(weight) for state, weight in masses.items()}
        oracle = brute_force(initial, 4)
        self.assertEqual(set(actual), set(oracle))
        for state, probability in oracle.items():
            self.assertAlmostEqual(actual[state], probability, places=14)
        self.assertAlmostEqual(sum(actual.values()), 1.0, places=14)


    def test_retry_rejection_forward_matches_exhaustive_attempt_tree(self):
        # Toy encoder: a four-card deck (2 A, 2 B). Ordered pairs AA and BB are
        # rejected; mixed pairs are accepted. A rejected pair consumes
        # both cards. At most two rejections may precede the accepted pair.
        initial = (2, 2)
        rejected = {(0, 0), (1, 1)}
        max_rejections = 2

        def draw_one(state):
            current = initial if sum(state) == 0 else state
            total = sum(current)
            outcomes = []
            for card_class, count in enumerate(current):
                if count:
                    post = list(current)
                    post[card_class] -= 1
                    outcomes.append((tuple(post), card_class, count / total))
            return outcomes

        def draw_pairs(state):
            outcomes = []
            for after_first, first, p_first in draw_one(state):
                for after_second, second, p_second in draw_one(after_first):
                    outcomes.append((after_second, (first, second), p_first * p_second))
            return outcomes

        # Independent recursive tree enumeration. Rejected attempts recurse;
        # accepted attempts terminate. The retry cap is explicit.
        def enumerate_attempts(state, rejections_left, probability=1.0):
            accepted = {}
            for post, pair, pair_probability in draw_pairs(state):
                mass = probability * pair_probability
                if pair in rejected and rejections_left:
                    tail = enumerate_attempts(post, rejections_left - 1, mass)
                    for terminal, value in tail.items():
                        accepted[terminal] = accepted.get(terminal, 0.0) + value
                elif pair not in rejected:
                    accepted[post] = accepted.get(post, 0.0) + mass
            return accepted

        oracle = enumerate_attempts(initial, max_rejections)

        # Forward propagation over retry layers; rejected outcomes remain
        # live, accepted outcomes are accumulated as terminal probability.
        frontier = {initial: 0.0}
        accepted_mass = {}
        for rejection_count in range(max_rejections + 1):
            edges = []
            accepted_edges = []
            for state, log_mass in frontier.items():
                for post, pair, probability in draw_pairs(state):
                    edge = (state, post, math.log(probability))
                    if pair in rejected:
                        if rejection_count < max_rejections:
                            edges.append(edge)
                    else:
                        accepted_edges.append((post, log_mass + math.log(probability)))
            for terminal, log_mass in accepted_edges:
                accepted_mass[terminal] = logsumexp(
                    (accepted_mass[terminal], log_mass)
                ) if terminal in accepted_mass else log_mass
            frontier = forward_layer(frontier, edges)

        actual = {state: math.exp(weight) for state, weight in accepted_mass.items()}
        self.assertEqual(set(actual), set(oracle))
        for state, probability in oracle.items():
            self.assertAlmostEqual(actual[state], probability, places=13)
        self.assertAlmostEqual(sum(actual.values()), sum(oracle.values()), places=13)


    def test_class_count_state_matches_labeled_physical_card_oracle(self):
        # Four physically distinct cards, but future rules depend only on
        # their class. AA and BB are rejected; mixed pairs are accepted.
        # Compare a labeled-card exhaustive oracle with class-count forward.
        physical_initial = ("A0", "A1", "B0", "B1")
        max_rejections = 2

        def cls(card):
            return card[0]

        def physical_pair_draws(remaining):
            deck = physical_initial if not remaining else remaining
            n = len(deck)
            outcomes = []
            for i, first in enumerate(deck):
                after_first = deck[:i] + deck[i + 1:]
                for j, second in enumerate(after_first):
                    after_second = after_first[:j] + after_first[j + 1:]
                    outcomes.append((
                        after_second, (cls(first), cls(second)),
                        1.0 / n / (n - 1),
                    ))
            return outcomes

        def labeled_oracle(remaining, rejections_left, mass=1.0):
            result = {}
            for post, pair, probability in physical_pair_draws(remaining):
                path_mass = mass * probability
                if pair[0] == pair[1]:
                    if rejections_left:
                        tail = labeled_oracle(post, rejections_left - 1, path_mass)
                        for terminal, value in tail.items():
                            key = tuple(sorted(terminal))
                            result[key] = result.get(key, 0.0) + value
                else:
                    key = tuple(sorted(post))
                    result[key] = result.get(key, 0.0) + path_mass
            return result

        # Class-count forward implementation, with an independent transition
        # construction and log-space aggregation.
        def count_pair_draws(state):
            current = (2, 2) if sum(state) == 0 else state
            n = sum(current)
            out = []
            for first, count_first in enumerate(current):
                if not count_first:
                    continue
                after_first = list(current)
                after_first[first] -= 1
                remaining = sum(after_first)
                for second, count_second in enumerate(after_first):
                    if not count_second:
                        continue
                    post = after_first.copy()
                    post[second] -= 1
                    out.append((
                        tuple(post), (first, second),
                        count_first / n * count_second / remaining,
                    ))
            return out

        frontier = {(2, 2): 0.0}
        accepted = {}
        for rejection_count in range(max_rejections + 1):
            edges = []
            for state, log_mass in frontier.items():
                for post, pair, probability in count_pair_draws(state):
                    weight = log_mass + math.log(probability)
                    if pair[0] == pair[1]:
                        if rejection_count < max_rejections:
                            edges.append((state, post, math.log(probability)))
                    else:
                        accepted[post] = logsumexp(
                            (accepted[post], weight)
                        ) if post in accepted else weight
            frontier = forward_layer(frontier, edges)

        aggregated_oracle = {}
        for remaining, probability in labeled_oracle(physical_initial, max_rejections).items():
            counts = (sum(card.startswith("A") for card in remaining),
                      sum(card.startswith("B") for card in remaining))
            aggregated_oracle[counts] = aggregated_oracle.get(counts, 0.0) + probability

        actual = {state: math.exp(weight) for state, weight in accepted.items()}
        self.assertEqual(set(actual), set(aggregated_oracle))
        for state, probability in aggregated_oracle.items():
            self.assertAlmostEqual(actual[state], probability, places=13)
        self.assertAlmostEqual(sum(actual.values()), sum(aggregated_oracle.values()), places=13)


    def test_real_78_card_pair_classes_match_labeled_card_enumeration(self):
        # Exhaust all 78*77 ordered physical draws from the pinned mapping.
        # This checks that class-count probabilities preserve card identity
        # when ambiguity/rejection depends only on the two table classes.
        import csv
        from collections import Counter, defaultdict

        mapping_path = ROOT / "references" / "naibbe_tables.csv"
        with mapping_path.open(encoding="utf-8-sig", newline="") as handle:
            glyph_map = {row["code"]: row["glyphs"] for row in csv.DictReader(handle)}

        tables = ("alpha", "beta1", "beta2", "beta3", "gamma1", "gamma2")
        counts = (28, 14, 11, 11, 7, 7)
        physical_cards = tuple(
            (table, copy_index)
            for table, count in zip(tables, counts)
            for copy_index in range(count)
        )
        self.assertEqual(len(physical_cards), 78)

        # Independently derive ambiguity rejection for each plaintext pair.
        unigram_glyphs = {
            glyph for code, glyph in glyph_map.items()
            if code.startswith("unigram_")
        }
        bigram_catalog = defaultdict(set)
        for first_table in tables:
            for first_letter in "abcdefghijklmnopqrstuvwxyz":
                prefix = glyph_map.get(f"prefix_{first_table}_{first_letter}")
                if prefix is None:
                    continue
                for second_table in tables:
                    for second_letter in "abcdefghijklmnopqrstuvwxyz":
                        suffix = glyph_map.get(f"suffix_{second_table}_{second_letter}")
                        if suffix is not None:
                            bigram_catalog[prefix + suffix].add(
                                (first_table, first_letter, second_table, second_letter)
                            )

        letters = sorted({
            code.rsplit("_", 1)[1] for code in glyph_map
            if code.startswith("prefix_")
        })
        rejected = {}
        for first_letter in letters:
            for second_letter in letters:
                bad = set()
                for first_table in tables:
                    for second_table in tables:
                        glyph = (
                            glyph_map[f"prefix_{first_table}_{first_letter}"] +
                            glyph_map[f"suffix_{second_table}_{second_letter}"]
                        )
                        pair_codes = bigram_catalog[glyph]
                        if glyph in unigram_glyphs or len(pair_codes) != 1:
                            bad.add((first_table, second_table))
                rejected[first_letter + second_letter] = bad

        # Labeled physical-card enumeration: 6006 equiprobable ordered pairs.
        physical = Counter()
        for first_index, first_card in enumerate(physical_cards):
            for second_index, second_card in enumerate(physical_cards):
                if first_index == second_index:
                    continue
                physical[(first_card[0], second_card[0])] += 1

        # Count-state formula, derived from remaining physical multiplicities.
        grouped = Counter()
        total = len(physical_cards)
        for first_index, first_table in enumerate(tables):
            for second_index, second_table in enumerate(tables):
                n_first = counts[first_index]
                n_second_after_first = counts[tables.index(second_table)] - (
                    1 if first_table == second_table else 0
                )
                grouped[(first_table, second_table)] = n_first * n_second_after_first

        self.assertEqual(physical, grouped)
        self.assertEqual(sum(physical.values()), 78 * 77)
        self.assertEqual(sum(grouped.values()), 78 * 77)
        # Rejection is a deterministic function of class pair + plaintext pair;
        # no physical card identity appears in the rule.
        for plaintext_pair, rejected_classes in rejected.items():
            self.assertTrue(all(
                first in tables and second in tables
                for first, second in rejected_classes
            ))
            # Compare rejected probability mass under physical identities
            # and class-count multiplicities for every plaintext pair.
            physical_rejected = sum(
                multiplicity
                for (first, second), multiplicity in physical.items()
                if (first, second) in rejected_classes
            )
            grouped_rejected = sum(
                multiplicity
                for (first, second), multiplicity in grouped.items()
                if (first, second) in rejected_classes
            )
            self.assertEqual(physical_rejected, grouped_rejected)
            self.assertGreaterEqual(physical_rejected, 0)


    def test_two_symbol_exact_forward_matches_full_retry_tree(self):
        # Two consecutive plaintext bigrams with different rejection rules.
        # The independent oracle enumerates complete attempt histories;
        # forward propagation merges only identical (deck, symbol, retry)
        # states and sums their masses.
        initial = (2, 2)
        accepted_pairs = ((0, 1), (1, 0))
        rejected_by_symbol = (
            {(0, 0), (1, 1)},
            {(0, 1)},
        )
        retry_cap = 1

        def draw_pairs(state):
            current = initial if sum(state) == 0 else state
            n = sum(current)
            out = []
            for first, count_first in enumerate(current):
                if not count_first:
                    continue
                after_first = list(current)
                after_first[first] -= 1
                remaining = sum(after_first)
                for second, count_second in enumerate(after_first):
                    if not count_second:
                        continue
                    post = after_first.copy()
                    post[second] -= 1
                    out.append((tuple(post), (first, second),
                                count_first / n * count_second / remaining))
            return out

        def oracle_symbol(state, symbol, probability, result):
            accepted_pair = accepted_pairs[symbol]
            rejected = rejected_by_symbol[symbol]

            def attempts(current, rejects_left, mass):
                for post, pair, p in draw_pairs(current):
                    path_mass = mass * p
                    if pair == accepted_pair:
                        if symbol == len(accepted_pairs) - 1:
                            result[post] = result.get(post, 0.0) + path_mass
                        else:
                            oracle_symbol(post, symbol + 1, path_mass, result)
                    elif pair in rejected and rejects_left:
                        attempts(post, rejects_left - 1, path_mass)
            attempts(state, retry_cap, probability)

        expected = {}
        oracle_symbol(initial, 0, 1.0, expected)

        # Exact forward pass. Retry depth is retained until an accepted
        # pair advances to the next symbol; identical destination states merge.
        frontier = {initial: 0.0}
        for symbol, accepted_pair in enumerate(accepted_pairs):
            rejected = rejected_by_symbol[symbol]
            next_frontier = {}
            retry_frontier = frontier
            for retry_index in range(retry_cap + 1):
                following_retries = []
                for state, log_mass in retry_frontier.items():
                    for post, pair, probability in draw_pairs(state):
                        contribution = log_mass + math.log(probability)
                        if pair == accepted_pair:
                            next_frontier.setdefault(post, []).append(contribution)
                        elif pair in rejected and retry_index < retry_cap:
                            following_retries.append((post, contribution))
                merged_retry = {}
                for post, contribution in following_retries:
                    merged_retry.setdefault(post, []).append(contribution)
                retry_frontier = {
                    post: logsumexp(weights)
                    for post, weights in merged_retry.items()
                }
            frontier = {
                post: logsumexp(weights)
                for post, weights in next_frontier.items()
            }

        actual = {state: math.exp(weight) for state, weight in frontier.items()}
        self.assertEqual(set(actual), set(expected))
        for state, probability in expected.items():
            self.assertAlmostEqual(actual[state], probability, places=13)
        self.assertAlmostEqual(sum(actual.values()), sum(expected.values()), places=13)



    def test_forward_sums_convergent_histories_before_shared_suffix(self):
        # Two distinct histories reach the same complete state. Both then
        # traverse the same suffix. Forward probability must retain both
        # histories; Viterbi keeps only the larger one.
        import math

        log_mass = math.log
        first = forward_layer(
            {"history_A": log_mass(0.2), "history_B": log_mass(0.3)},
            [
                ("history_A", "merged_state", log_mass(1.0)),
                ("history_B", "merged_state", log_mass(1.0)),
            ],
        )
        self.assertAlmostEqual(math.exp(first["merged_state"]), 0.5, places=14)

        second = forward_layer(
            first,
            [("merged_state", "terminal", log_mass(0.7))],
        )
        forward_probability = math.exp(second["terminal"])
        viterbi_probability = 0.3 * 0.7

        self.assertAlmostEqual(forward_probability, 0.35, places=14)
        self.assertAlmostEqual(viterbi_probability, 0.21, places=14)
        self.assertGreater(forward_probability, viterbi_probability)
        self.assertAlmostEqual(
            forward_probability / viterbi_probability, 5.0 / 3.0, places=14
        )


    def test_forward_preserves_distinct_output_histories_after_state_merge(self):
        # Distinct texts may share the same future decoder state. Their
        # state mass can be combined for reachability, but not assigned to
        # either text: retain a separate output-conditioned mass.
        from naibbe_forward_semiring import forward_layer, forward_layer_with_outputs

        start = {("deck0", ()): 0.0}
        first = forward_layer_with_outputs(
            start,
            (("deck0", "deck1", "a", math.log(0.4)),
             ("deck0", "deck1", "b", math.log(0.6))),
        )
        self.assertAlmostEqual(math.exp(first[("deck1", ("a",))]), 0.4)
        self.assertAlmostEqual(math.exp(first[("deck1", ("b",))]), 0.6)

        # Same output reached by two parallel paths is summed, while the
        # distinct output remains a separate hypothesis.
        second = forward_layer_with_outputs(
            first,
            (("deck1", "deck2", "x", math.log(0.5)),
             ("deck1", "deck2", "x", math.log(0.25))),
        )
        self.assertAlmostEqual(
            math.exp(second[("deck2", ("a", "x"))]), 0.3, places=14
        )
        self.assertAlmostEqual(
            math.exp(second[("deck2", ("b", "x"))]), 0.45, places=14
        )
        self.assertEqual(len(second), 2)


    def test_output_conditioned_forward_sums_only_identical_text_histories(self):
        from naibbe_forward_semiring import forward_layer_with_outputs

        # Two distinct hidden paths emit the same symbol and converge; a
        # third emits another symbol. Only the identical output histories
        # may be merged at the shared decoder state.
        first = forward_layer_with_outputs(
            {("start", ()): 0.0},
            (("start", "joined", "a", math.log(0.2)),
             ("start", "joined", "a", math.log(0.3)),
             ("start", "joined", "b", math.log(0.5))),
        )
        self.assertAlmostEqual(
            math.exp(first[("joined", ("a",))]), 0.5, places=14
        )
        self.assertAlmostEqual(
            math.exp(first[("joined", ("b",))]), 0.5, places=14
        )
        self.assertEqual(len(first), 2)

        second = forward_layer_with_outputs(
            first,
            (("joined", "terminal", "x", math.log(0.4)),),
        )
        self.assertAlmostEqual(
            math.exp(second[("terminal", ("a", "x"))]), 0.2, places=14
        )
        self.assertAlmostEqual(
            math.exp(second[("terminal", ("b", "x"))]), 0.2, places=14
        )


    def test_output_conditioned_forward_matches_independent_path_enumeration(self):
        # Exhaustive oracle over a two-layer hidden-state graph. It retains
        # complete emitted strings and independently sums path probabilities.
        from collections import defaultdict
        from naibbe_forward_semiring import forward_layer_with_outputs

        layers = [
            (("s", "u", "a", 0.2), ("s", "u", "a", 0.3),
             ("s", "v", "b", 0.5)),
            (("u", "t", "x", 0.4), ("u", "t", "y", 0.6),
             ("v", "t", "x", 1.0)),
        ]

        paths = [("s", (), 1.0)]
        for layer in layers:
            expanded = []
            for state, output, mass in paths:
                for source, destination, emitted, weight in layer:
                    if source == state:
                        expanded.append(
                            (destination, output + (emitted,), mass * weight)
                        )
            paths = expanded

        oracle = defaultdict(float)
        for state, output, mass in paths:
            oracle[(state, output)] += mass

        frontier = {("s", ()): 0.0}
        for layer in layers:
            frontier = forward_layer_with_outputs(
                frontier,
                tuple((src, dst, symbol, math.log(weight))
                      for src, dst, symbol, weight in layer),
            )
        actual = {key: math.exp(value) for key, value in frontier.items()}

        self.assertEqual(set(actual), set(oracle))
        for key, probability in oracle.items():
            self.assertAlmostEqual(actual[key], probability, places=14)

        # Marginalizing over output strings must recover the state-only
        # forward mass at the terminal state.
        self.assertAlmostEqual(sum(actual.values()), 1.0, places=14)
        self.assertAlmostEqual(sum(oracle.values()), 1.0, places=14)

        state_only = {"s": 0.0}
        for layer in layers:
            state_only = forward_layer(
                state_only,
                tuple((src, dst, math.log(weight))
                      for src, dst, _symbol, weight in layer),
            )
        self.assertAlmostEqual(
            sum(actual.values()), math.exp(state_only["t"]), places=14
        )


    def test_pinned_naibbe_catalog_rejection_partition_matches_78_card_oracle(self):
        # Exercise the production catalog builder against an independent
        # physical-card oracle for every plaintext letter pair.
        import csv
        from collections import defaultdict
        from naibbe_stateful_inverse import DEFAULT_DECK, build_catalog

        mapping_path = ROOT / "references" / "naibbe_tables.csv"
        with mapping_path.open(encoding="utf-8-sig", newline="") as handle:
            glyph_map = {row["code"]: row["glyphs"] for row in csv.DictReader(handle)}

        unigrams, accepted, rejected, unigram_glyphs, bigram_catalog = build_catalog(glyph_map)
        tables = tuple(DEFAULT_DECK)
        letters = sorted({letter for _, letter in
                          (code.split("_", 2)[1:] for code in glyph_map
                           if code.startswith("prefix_"))})
        total_cards = sum(DEFAULT_DECK.values())
        physical_cards = tuple(
            table for table, count in DEFAULT_DECK.items()
            for _ in range(count)
        )
        self.assertEqual(total_cards, 78)
        self.assertEqual(len(physical_cards), 78)

        for first_letter in letters:
            for second_letter in letters:
                plaintext_pair = first_letter + second_letter
                independent_rejected = set()
                for first_table in tables:
                    for second_table in tables:
                        glyph = (
                            glyph_map[f"prefix_{first_table}_{first_letter}"] +
                            glyph_map[f"suffix_{second_table}_{second_letter}"]
                        )
                        if (glyph in unigram_glyphs or
                                len(bigram_catalog[glyph]) != 1):
                            independent_rejected.add((first_table, second_table))

                self.assertEqual(rejected[plaintext_pair], independent_rejected)

                physical_reject = 0
                physical_total = 0
                for i, first_table in enumerate(physical_cards):
                    for j, second_table in enumerate(physical_cards):
                        if i == j:
                            continue
                        physical_total += 1
                        if (first_table, second_table) in independent_rejected:
                            physical_reject += 1

                class_reject = 0
                for first_table, first_count in DEFAULT_DECK.items():
                    for second_table, second_count in DEFAULT_DECK.items():
                        multiplicity = first_count * (
                            second_count - (1 if first_table == second_table else 0)
                        )
                        if (first_table, second_table) in rejected[plaintext_pair]:
                            class_reject += multiplicity

                self.assertEqual(physical_total, 78 * 77)
                self.assertEqual(physical_reject, class_reject)
                self.assertGreaterEqual(physical_reject, 0)
                self.assertLessEqual(physical_reject, physical_total)


    def test_forward_outputs_merge_only_when_output_histories_match(self):
        # Distinct emitted symbols stay separate even when decoder states merge.
        masses = {("start", ()): 0.0}
        transitions = (
            ("start", "joined", "a", math.log(0.2)),
            ("start", "joined", "b", math.log(0.3)),
            ("start", "joined", "a", math.log(0.5)),
        )
        actual = forward_layer_with_outputs(masses, transitions)
        self.assertEqual(set(actual), {
            ("joined", ("a",)), ("joined", ("b",)),
        })
        self.assertAlmostEqual(actual[("joined", ("a",))], math.log(0.7), places=14)
        self.assertAlmostEqual(actual[("joined", ("b",))], math.log(0.3), places=14)
        self.assertAlmostEqual(sum(math.exp(v) for v in actual.values()), 1.0, places=14)

    def test_forward_outputs_preserve_prefix_and_merge_identical_suffix_paths(self):
        # Different output prefixes remain distinct after the same suffix;
        # parallel paths with identical complete output are summed.
        masses = {
            ("state_A", ("x",)): math.log(0.2),
            ("state_B", ("y",)): math.log(0.3),
        }
        transitions = (
            ("state_A", "end", "z", math.log(0.5)),
            ("state_A", "end", "z", math.log(0.5)),
            ("state_B", "end", "z", math.log(1.0)),
        )
        actual = forward_layer_with_outputs(masses, transitions)
        self.assertEqual(set(actual), {
            ("end", ("x", "z")), ("end", ("y", "z")),
        })
        self.assertAlmostEqual(math.exp(actual[("end", ("x", "z"))]), 0.2, places=14)
        self.assertAlmostEqual(math.exp(actual[("end", ("y", "z"))]), 0.3, places=14)


if __name__ == "__main__":
    unittest.main(verbosity=2)
