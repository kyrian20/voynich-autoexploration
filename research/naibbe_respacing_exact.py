"""Exact plaintext respacing probabilities for pinned Naibbe v2.

This module covers only the respacing subchannel. It does not claim to
marginalize card draws, ambiguity retries, or deck resets.
"""
from __future__ import annotations

from collections.abc import Iterator
from math import log

UNIGRAM_WEIGHT = 17
BIGRAM_WEIGHT = 19
TOTAL_WEIGHT = 36


def enumerate_segmentations(length: int) -> Iterator[tuple[tuple[int, ...], float]]:
    """Yield every valid 1/2-character segmentation and its exact probability.

    The encoder chooses unigram with 17/36 or bigram with 19/36 whenever
    at least two characters remain. A final single character is forced.
    """
    if type(length) is not int or length < 1:
        raise ValueError("length must be a positive integer")

    def visit(remaining: int, chunks: tuple[int, ...], probability: float):
        if remaining == 0:
            yield chunks, probability
            return
        if remaining == 1:
            yield chunks + (1,), probability
            return
        yield from visit(remaining - 1, chunks + (1,),
                         probability * UNIGRAM_WEIGHT / TOTAL_WEIGHT)
        yield from visit(remaining - 2, chunks + (2,),
                         probability * BIGRAM_WEIGHT / TOTAL_WEIGHT)

    yield from visit(length, (), 1.0)


def segmentation_log_probability(chunks: tuple[int, ...]) -> float:
    """Return log probability for a segmentation, rejecting invalid paths."""
    if not chunks or any(x not in (1, 2) for x in chunks):
        raise ValueError("chunks must be a non-empty sequence of 1s and 2s")
    score = 0.0
    for index, chunk in enumerate(chunks):
        if index == len(chunks) - 1 and chunk == 1:
            # The final singleton is forced only when one character remains;
            # this condition is checked by the length recurrence below.
            continue
        score += log((UNIGRAM_WEIGHT if chunk == 1 else BIGRAM_WEIGHT)
                     / TOTAL_WEIGHT)
    return score


def valid_for_length(chunks: tuple[int, ...], length: int) -> bool:
    """Check that the final singleton rule is respected for this length."""
    if not chunks or any(x not in (1, 2) for x in chunks):
        return False
    remaining = length
    for chunk in chunks:
        if remaining == 1:
            return chunk == 1 and sum(chunks[chunks.index(chunk):]) == 1
        if chunk > remaining:
            return False
        remaining -= chunk
    return remaining == 0
