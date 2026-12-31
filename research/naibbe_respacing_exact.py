"""Exact plaintext respacing prior for the pinned Naibbe v2 chunker.

A non-final one-letter chunk has probability 17/36; a two-letter chunk
has probability 19/36. If exactly one plaintext character remains, the
encoder emits that singleton deterministically (probability 1).
This module models chunk boundaries only; it does not recover original
word spaces, which the encoder removes.
"""
from __future__ import annotations

import math
from collections.abc import Iterator, Sequence

RESPACING = 17
DENOMINATOR = 36
UNIGRAM_PROB = RESPACING / DENOMINATOR
BIGRAM_PROB = (DENOMINATOR - RESPACING) / DENOMINATOR


def segment_log_probability(chunks: Sequence[str]) -> float:
    """Return log P(chunks) under the exact 17/36 respacing process.

    Every chunk except a final forced singleton is a stochastic decision.
    A final two-character chunk remains a stochastic bigram decision.
    """
    if any(len(chunk) not in (1, 2) for chunk in chunks):
        raise ValueError("respacing chunks must contain one or two characters")
    if not chunks:
        return 0.0

    score = 0.0
    for index, chunk in enumerate(chunks):
        forced_final_singleton = index == len(chunks) - 1 and len(chunk) == 1
        if not forced_final_singleton:
            score += math.log(UNIGRAM_PROB if len(chunk) == 1 else BIGRAM_PROB)
    return score


def segmentations(text: str) -> Iterator[tuple[str, ...]]:
    """Yield every 1/2-character segmentation in deterministic order."""
    if not text:
        yield ()
        return

    def visit(offset: int, prefix: tuple[str, ...]):
        remaining = len(text) - offset
        if remaining == 0:
            yield prefix
        elif remaining == 1:
            yield prefix + (text[offset:],)  # forced singleton
        else:
            yield from visit(offset + 1, prefix + (text[offset:offset + 1],))
            yield from visit(offset + 2, prefix + (text[offset:offset + 2],))

    yield from visit(0, ())


def segmentation_probability(text: str, chunks: Sequence[str]) -> float:
    """Probability of one segmentation, rejecting chunks that do not join to text."""
    if "".join(chunks) != text:
        raise ValueError("chunks do not concatenate to text")
    return math.exp(segment_log_probability(chunks))
