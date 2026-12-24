"""Uniform sampler over complete segmentations of an observed glyph string.

Each distinct segmentation path has equal probability. This is deliberately
not a lexicographic tie-break and not a maximum-score decoder.
"""
from functools import lru_cache
import random


def _transitions(ciphertext, inverse, pos):
    for token in sorted(inverse):
        if token and ciphertext.startswith(token, pos):
            yield pos + len(token), inverse[token]


def count_paths(ciphertext, inverse):
    """Count complete paths; return 0 when no complete segmentation exists."""
    @lru_cache(maxsize=None)
    def visit(pos):
        if pos == len(ciphertext):
            return 1
        return sum(visit(end) for end, _ in _transitions(ciphertext, inverse, pos))
    return visit(0)


def sample_uniform_path(ciphertext, inverse, rng):
    """Sample uniformly from complete paths using downstream path counts."""
    @lru_cache(maxsize=None)
    def completions(pos):
        if pos == len(ciphertext):
            return 1
        return sum(completions(end) for end, _ in _transitions(ciphertext, inverse, pos))

    total = completions(0)
    if total == 0:
        return None
    pos = 0
    output = []
    while pos < len(ciphertext):
        choices = []
        for end, plaintext in _transitions(ciphertext, inverse, pos):
            weight = completions(end)
            if weight:
                choices.append((end, plaintext, weight))
        ticket = rng.randrange(sum(item[2] for item in choices))
        for end, plaintext, weight in choices:
            if ticket < weight:
                output.append(plaintext)
                pos = end
                break
            ticket -= weight
    return "".join(output)
