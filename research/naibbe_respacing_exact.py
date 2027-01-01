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
        elif remaining == 1:
            yield chunks + (1,), probability
        else:
            yield from visit(remaining - 1, chunks + (1,),
                             probability * UNIGRAM_WEIGHT / TOTAL_WEIGHT)
            yield from visit(remaining - 2, chunks + (2,),
                             probability * BIGRAM_WEIGHT / TOTAL_WEIGHT)

    yield from visit(length, (), 1.0)


def segmentation_log_probability(chunks: tuple[int, ...], length: int) -> float:
    """Return exact log probability; reject segmentations impossible at length."""
    if type(length) is not int or length < 1:
        raise ValueError("length must be a positive integer")
    if not chunks or any(type(x) is not int or x not in (1, 2) for x in chunks):
        raise ValueError("chunks must be a non-empty sequence of 1s and 2s")

    remaining = length
    score = 0.0
    for index, chunk in enumerate(chunks):
        if remaining == 1:
            if chunk != 1 or index != len(chunks) - 1:
                raise ValueError("only a forced final singleton may remain")
            remaining = 0
            continue
        if chunk > remaining:
            raise ValueError("chunk exceeds remaining plaintext")
        weight = UNIGRAM_WEIGHT if chunk == 1 else BIGRAM_WEIGHT
        score += log(weight / TOTAL_WEIGHT)
        remaining -= chunk

    if remaining != 0:
        raise ValueError("segmentation does not consume plaintext")
    return score
