"""Exact plaintext respacing prior for the pinned Naibbe v2 chunker."""
from __future__ import annotations

import math
from collections.abc import Iterator, Sequence

RESPACING = 17
DENOMINATOR = 36
UNIGRAM_PROB = RESPACING / DENOMINATOR
BIGRAM_PROB = (DENOMINATOR - RESPACING) / DENOMINATOR


def segment_log_probability(chunks: Sequence[str]) -> float:
    """Log probability; a final singleton is forced, a final bigram is not."""
    if any(len(chunk) not in (1, 2) for chunk in chunks):
        raise ValueError("respacing chunks must contain one or two characters")
    score = 0.0
    for index, chunk in enumerate(chunks):
        if index == len(chunks) - 1 and len(chunk) == 1:
            continue
        score += math.log(UNIGRAM_PROB if len(chunk) == 1 else BIGRAM_PROB)
    return score


def segmentations(text: str) -> Iterator[tuple[str, ...]]:
    """Yield every 1/2-character segmentation, forcing a final singleton."""
    def visit(offset: int, prefix: tuple[str, ...]):
        remaining = len(text) - offset
        if remaining == 0:
            yield prefix
        elif remaining == 1:
            yield prefix + (text[offset:],)
        else:
            yield from visit(offset + 1, prefix + (text[offset:offset + 1],))
            yield from visit(offset + 2, prefix + (text[offset:offset + 2],))

    yield from visit(0, ())


def segmentation_probability(text: str, chunks: Sequence[str]) -> float:
    """Probability of one segmentation; reject chunks not matching text."""
    if "".join(chunks) != text:
        raise ValueError("chunks do not concatenate to text")
    return math.exp(segment_log_probability(chunks))
