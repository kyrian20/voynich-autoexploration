"""Exact finite-deck toy channel for Naibbe-style bigram retries.

This is a small-state oracle, not the 78-card production inverse. It
marginalizes ordered class draws, ambiguity retries, deck recycling, and
last-rejected-pair fallback for a caller-supplied toy deck.
"""
from __future__ import annotations

from collections import defaultdict
from itertools import product
from typing import Mapping

State = tuple[int, ...]
Pair = tuple[int, int]


def _validate(deck: tuple[int, ...], state: State, pair_to_glyph: Mapping[Pair, str],
              rejected: frozenset[Pair], max_attempts: int) -> None:
    if not deck or any(type(n) is not int or n < 0 for n in deck):
        raise ValueError("deck counts must be non-negative integers and non-empty")
    if len(state) != len(deck) or any(type(n) is not int or n < 0 for n in state):
        raise ValueError("state must contain one non-negative count per deck class")
    if any(s > d for s, d in zip(state, deck)):
        raise ValueError("remaining state cannot exceed initial deck")
    if type(max_attempts) is not int or max_attempts < 1:
        raise ValueError("max_attempts must be a positive integer")
    expected = set(product(range(len(deck)), repeat=2))
    if set(pair_to_glyph) != expected:
        raise ValueError("pair_to_glyph must define every ordered class pair")
    if not rejected <= expected:
        raise ValueError("rejected pair outside deck classes")


def draw_distribution(state: State, deck: tuple[int, ...]) -> dict[tuple[int, State], float]:
    """Exact next-class distribution; recycle only when no cards remain."""
    current = deck if sum(state) == 0 else state
    total = sum(current)
    if total == 0:
        raise ValueError("initial deck must contain at least one card")
    outcomes: dict[tuple[int, State], float] = {}
    for cls, count in enumerate(current):
        if count:
            after = list(current)
            after[cls] -= 1
            outcomes[(cls, tuple(after))] = count / total
    return outcomes


def draw_pair_distribution(state: State, deck: tuple[int, ...]) -> dict[tuple[Pair, State], float]:
    """Draw two cards sequentially, including a recycle between the draws."""
    result: dict[tuple[Pair, State], float] = defaultdict(float)
    for (first, after_first), p_first in draw_distribution(state, deck).items():
        for (second, after_second), p_second in draw_distribution(after_first, deck).items():
            result[((first, second), after_second)] += p_first * p_second
    return dict(result)


def emission_distribution(
    state: State,
    deck: tuple[int, ...],
    pair_to_glyph: Mapping[Pair, str],
    rejected_pairs: frozenset[Pair],
    max_attempts: int,
) -> dict[tuple[str, State], float]:
    """Marginal P(emitted glyph, final state), including terminal fallback.

    Every rejected attempt consumes two sequential draws. Before the final
    attempt, rejected outcomes continue. On the final rejected attempt the
    encoder emits that rejected pair's glyph (fallback). Accepted pairs emit
    immediately. Probability mass is summed over all latent retry histories.
    """
    _validate(deck, state, pair_to_glyph, rejected_pairs, max_attempts)
    frontier: dict[State, float] = {state: 1.0}
    emitted: dict[tuple[str, State], float] = defaultdict(float)

    for attempt in range(1, max_attempts + 1):
        next_frontier: dict[State, float] = defaultdict(float)
        for current, p_current in frontier.items():
            for (pair, after), p_pair in draw_pair_distribution(current, deck).items():
                p = p_current * p_pair
                glyph = pair_to_glyph[pair]
                if pair not in rejected_pairs or attempt == max_attempts:
                    emitted[(glyph, after)] += p
                else:
                    next_frontier[after] += p
        frontier = next_frontier
        if not frontier:
            break

    return dict(emitted)


def glyph_marginal(distribution: Mapping[tuple[str, State], float]) -> dict[str, float]:
    result: dict[str, float] = defaultdict(float)
    for (glyph, _state), probability in distribution.items():
        result[glyph] += probability
    return dict(result)
