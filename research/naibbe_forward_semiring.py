"""Small exact log-semiring primitives for forward dynamic programming.

This module deliberately does not define Naibbe transitions. It provides the
numerically stable aggregation primitive needed when distinct paths converge
on the same *complete* decoder state. Callers remain responsible for including
all future-relevant information in their state key (deck, retries, offset,
language-model context, and terminal/respacing status).
"""
from __future__ import annotations

import math
from collections.abc import Iterable, Hashable, Mapping


def logsumexp(values: Iterable[float]) -> float:
    """Stable log(sum(exp(values))); returns -inf for an empty collection."""
    items = tuple(values)
    if not items:
        return -math.inf
    if any(math.isnan(value) for value in items):
        raise ValueError("log weights must not contain NaN")
    peak = max(items)
    if peak == -math.inf:
        return -math.inf
    if peak == math.inf:
        return math.inf
    return peak + math.log(math.fsum(math.exp(value - peak) for value in items))


def merge_log_masses(
    contributions: Mapping[Hashable, Iterable[float]],
) -> dict[Hashable, float]:
    """Sum incoming path masses independently for each destination state."""
    return {state: logsumexp(weights) for state, weights in contributions.items()}


def forward_layer(
    masses: Mapping[Hashable, float],
    transitions: Iterable[tuple[Hashable, Hashable, float]],
) -> dict[Hashable, float]:
    """Propagate one acyclic layer of weighted edges in the log semiring.

    Each edge is (source_state, destination_state, log_transition_probability).
    Missing source states are ignored. Parallel edges and convergent paths are
    summed, never maxed. This is a primitive, not yet the full Naibbe decoder.
    """
    incoming: dict[Hashable, list[float]] = {}
    for source, destination, log_weight in transitions:
        if math.isnan(log_weight):
            raise ValueError("transition log weight must not be NaN")
        if source in masses:
            incoming.setdefault(destination, []).append(
                masses[source] + log_weight
            )
    return merge_log_masses(incoming)


def forward_layer_with_outputs(
    masses: Mapping[tuple[Hashable, tuple[Hashable, ...]], float],
    transitions: Iterable[tuple[Hashable, Hashable, Hashable, float]],
) -> dict[tuple[Hashable, tuple[Hashable, ...]], float]:
    """Propagate while retaining distinct emitted output histories.

    Input keys are (decoder_state, emitted_output_tuple). Each edge is
    (source_state, destination_state, emitted_symbol, log_weight). Paths with
    the same destination state *and* same output history are summed; paths
    with different outputs remain separate even if their decoder states merge.

    This is useful for text-posterior bookkeeping, but can grow exponentially
    in the number of distinct outputs. It is not a substitute for a pruned
    decoder or a complete Naibbe transition model.
    """
    by_source: dict[Hashable, list[tuple[Hashable, float]]] = {}
    for (state, output), log_mass in masses.items():
        by_source.setdefault(state, []).append((output, log_mass))

    incoming: dict[tuple[Hashable, tuple[Hashable, ...]], list[float]] = {}
    for source, destination, emitted, log_weight in transitions:
        if math.isnan(log_weight):
            raise ValueError("transition log weight must not be NaN")
        for output, log_mass in by_source.get(source, ()):
            key = (destination, output + (emitted,))
            incoming.setdefault(key, []).append(log_mass + log_weight)
    return merge_log_masses(incoming)
