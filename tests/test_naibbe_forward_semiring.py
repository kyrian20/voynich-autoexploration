import math
import pathlib
import sys
import unittest

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "research"))
from naibbe_forward_semiring import forward_layer, logsumexp, merge_log_masses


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
        self.assertAlmostEqual(sum(actual.values()), 1.0, places=14)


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


if __name__ == "__main__":
    unittest.main(verbosity=2)
