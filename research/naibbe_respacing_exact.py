"""Exact plaintext chunking prior for pinned Naibbe v2 RESPACING=17.

The upstream forward process removes original whitespace, then repeatedly emits
one letter with probability 17/36 or two letters with probability 19/36.
If exactly one letter remains, it is emitted as a forced singleton (probability
1, not 17/36). This module scores only that latent 1/2-letter segmentation;
it does not recover original word spaces.
"""
from __future__ import annotations

import math
from collections.abc import Iterable

UNIGRAM_PROBABILITY = 17 / 36
BIGRAM_PROBABILITY = 19 / 36


def score_chunk_lengths(lengths: Iterable[int]) -> float:
    """Return log P(segmentation) under the exact RESPACING=17 process.

    A final singleton is forced iff it is the last chunk. All other singleton
    decisions cost log(17/36); each bigram decision costs log(19/36).
    """
    chunks = tuple(lengths)
    if any(type(n) is not int or n not in (1, 2) for n in chunks):
        raise ValueError("chunk lengths must contain only integer 1 or 2")
    score = 0.0
    for i, n in enumerate(chunks):
        if n == 1 and i == len(chunks) - 1:
            continue
        score += math.log(UNIGRAM_PROBABILITY if n == 1 else BIGRAM_PROBABILITY)
    return score


def segmentation_probability(lengths: Iterable[int]) -> float:
    """Return the probability of one legal segmentation."""
    return math.exp(score_chunk_lengths(lengths))


def enumerate_segmentations(n_letters: int) -> tuple[tuple[int, ...], ...]:
    """Enumerate all 1/2 compositions of n_letters, for exact toy checks."""
    if type(n_letters) is not int or n_letters < 0:
        raise ValueError("n_letters must be a non-negative integer")
    if n_letters == 0:
        return ((),)
    result: list[tuple[int, ...]] = []

    def visit(remaining: int, prefix: tuple[int, ...]) -> None:
        if remaining == 0:
            result.append(prefix)
            return
        if remaining >= 1:
            visit(remaining - 1, prefix + (1,))
        if remaining >= 2:
            visit(remaining - 2, prefix + (2,))

    visit(n_letters, ())
    return tuple(result)


def total_segmentation_probability(n_letters: int) -> float:
    """Sum probability over all segmentations; equals 1 for every n >= 0."""
    return sum(segmentation_probability(parts)
               for parts in enumerate_segmentations(n_letters))
