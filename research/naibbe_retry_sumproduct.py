"""Exact sum-product retry kernel for the pinned Naibbe v2 finite-deck channel.

This module computes the output-glyph distribution for one plaintext bigram,
summing *all* retry histories. It is intentionally separate from the existing
beam-pruned Viterbi decoder. Deck states are remaining counts by physical card
class; the deck is reshuffled only when exhausted, including between the two
draws of a pair. The final rejected pair is emitted on the last allowed
attempt, matching the upstream fallback rule.

The caller supplies exhaustive pair->glyph maps for uniquely decodable and
rejected class pairs, derived from the pinned glyph catalogue.
"""
from __future__ import annotations

import math
from collections.abc import Mapping
from typing import TypeAlias

State: TypeAlias = tuple[int, ...]
Pair: TypeAlias = tuple[int, int]


def _logaddexp(a: float, b: float) -> float:
    if a == -math.inf:
        return b
    if b == -math.inf:
        return a
    hi, lo = (a, b) if a >= b else (b, a)
    return hi + math.log1p(math.exp(lo - hi))


def _add_mass(target: dict[str, float], glyph: str, logp: float) -> None:
    target[glyph] = _logaddexp(target.get(glyph, -math.inf), logp)


def _pair_outcomes(state: State, initial: State):
    """Yield (ordered class pair, post-state, log probability)."""
    if len(state) != len(initial) or any(
        type(x) is not int or x < 0 for x in state + initial
    ):
        raise ValueError("invalid deck state")
    if any(x > y for x, y in zip(state, initial)):
        raise ValueError("remaining class count exceeds initial deck")
    first_state = initial if sum(state) == 0 else state
    first_total = sum(first_state)
    if first_total == 0:
        raise ValueError("initial deck must contain at least one card")

    for i, count_i in enumerate(first_state):
        if not count_i:
            continue
        after_first = list(first_state)
        after_first[i] -= 1
        second_state = initial if sum(after_first) == 0 else tuple(after_first)
        second_total = sum(second_state)
        for j, count_j in enumerate(second_state):
            if not count_j:
                continue
            after_second = list(second_state)
            after_second[j] -= 1
            yield (
                (i, j),
                tuple(after_second),
                math.log(count_i / first_total) + math.log(count_j / second_total),
            )


def exact_retry_emission_logprobs(
    initial: State,
    start: State,
    accepted_glyph_by_pair: Mapping[Pair, str],
    rejected_glyph_by_pair: Mapping[Pair, str],
    max_attempts: int = 10_000,
) -> dict[str, float]:
    """Return exact log P(emitted glyph | plaintext bigram, start deck state).

    Every ordered class pair must be classified as either uniquely decodable
    (accepted) or ambiguous (rejected). Non-target accepted outputs terminate
    the path and are included in the returned distribution. Rejected outputs
    retry until the last attempt, when the final rejected glyph is emitted by
    the upstream fallback. No beam pruning or max-path approximation is used.

    The output is normalized over all emitted glyphs when the two mappings
    partition every physically possible ordered class pair.
    """
    if type(max_attempts) is not int or max_attempts < 1:
        raise ValueError("max_attempts must be a positive integer")
    if set(accepted_glyph_by_pair) & set(rejected_glyph_by_pair):
        raise ValueError("a class pair cannot be both accepted and rejected")

    frontier: dict[State, float] = {start: 0.0}
    emitted: dict[str, float] = {}

    for attempt in range(max_attempts):
        next_frontier: dict[State, float] = {}
        last_attempt = attempt == max_attempts - 1
        for state, prefix_logp in frontier.items():
            outcomes = tuple(_pair_outcomes(state, initial))
            classified = set(accepted_glyph_by_pair) | set(rejected_glyph_by_pair)
            possible = {pair for pair, _, _ in outcomes}
            if possible - classified:
                raise ValueError(
                    f"unclassified physically possible pairs: {sorted(possible - classified)}"
                )
            for pair, post, draw_logp in outcomes:
                total_logp = prefix_logp + draw_logp
                if pair in accepted_glyph_by_pair:
                    _add_mass(emitted, accepted_glyph_by_pair[pair], total_logp)
                elif last_attempt:
                    _add_mass(emitted, rejected_glyph_by_pair[pair], total_logp)
                else:
                    next_frontier[post] = _logaddexp(
                        next_frontier.get(post, -math.inf), total_logp
                    )
        frontier = next_frontier
        if not frontier:
            break

    return emitted
