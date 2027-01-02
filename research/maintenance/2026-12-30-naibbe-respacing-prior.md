# Exact Naibbe v2 respacing prior — component correction

Date: 2026-12-30

## Action

Added an independent, dependency-free implementation of the latent plaintext
chunking prior used by Michael Greshko's pinned Naibbe v2 source:
`greshko/naibbe-cipher@5145f526b52741a6dca14201147f687e62c7162e`,
file `naibbe_v2.py`, with `RESPACING=17`.

The source's `respace_plaintext` uses `random.random() < 17/36` for a
one-letter chunk; otherwise it emits a two-letter chunk. If one letter remains,
it emits that singleton unconditionally. Therefore the exact decision
probabilities are 17/36 and 19/36, with a forced terminal singleton of
probability 1.

## Implemented

- `research/naibbe_respacing_exact.py`: log-probability for a candidate
  sequence of 1/2-letter chunks, plus exhaustive toy composition enumeration.
- `tests/test_naibbe_respacing_exact.py`: probability checks, forced-terminal
  singleton checks, invalid-input checks, and normalization for stream lengths
  0–24.

## Exact toy result

For every input length 0 through 24, the sum of probabilities across every
legal 1/2-letter segmentation is 1 within 1e-12. This validates the local
respacing prior and the terminal-singleton convention on exhaustive toy cases.

## Important scope boundary

This is a verified component, not yet an integrated decoder correction. The
existing `research/naibbe_stateful_inverse.py` remains unchanged and still
uses a bounded retry search (`retry_cap=4)); this branch does not claim to
model the upstream 10,000-attempt cap, fallback after exhaustion, or recover
original plaintext word spaces. The forward encoder strips all original
spaces before respacing, so those spaces are not identifiable from ciphertext
alone.

The next integration step must add this log prior to tokenization hypotheses
(one/two-letter glyph chunks), with the terminal singleton treated as forced,
then test against the pinned forward implementation and compare letter
recovery, glyph-token boundaries, inferred words, and original-space recovery
as separate metrics. Deck state, ambiguity retries, deck recycling, and
10,000-attempt fallback remain separate state-machine work.
