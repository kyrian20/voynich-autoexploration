# Naibbe v2 — exact plaintext respacing prior (2026-12-31)

## Action

Added `research/naibbe_respacing_exact.py` and
`tests/test_naibbe_respacing_exact.py` on branch
`research/naibbe-respacing-exact-prior-2026-12-31`.

The model assigns 17/36 to each stochastic one-character decision and
19/36 to each stochastic two-character decision. A final singleton,
when exactly one plaintext character remains, is forced and contributes
log-probability zero. A final bigram remains a stochastic 19/36 event.

The enumerator generates every 1/2-character segmentation and the tests
check that total probability is 1 for every input length 0 through 24.
The test suite also checks terminal-singleton and terminal-bigram cases,
invalid chunk lengths, text/segmentation agreement, and the empty input.

## Reproducibility

Run:
```sh
python -m unittest tests.test_naibbe_respacing_exact -v
```

Source revision for the inverse under review:
`research/naibbe_stateful_inverse.py` at master blob
`8dc8baaa850353e5266908ea497e72e2e8450af1`.

## Result and status

Implementation and tests are committed to the research branch. Remote CI
has not yet been checked for the final branch commit; no test is claimed
as remotely passed until its Actions job completes.

## Limitations

- This is an exact prior for plaintext chunk boundaries only. It is not
  yet integrated into `decode_stream` or `bigram_paths`.
- The existing inverse remains a bounded Viterbi approximation with
  `retry_cap=4`, not an exact posterior.
- The inverse still needs the pinned forward's complete retry/rejection,
  reset, and exhaustion-fallback semantics.
- Ciphertext-to-plaintext letter recovery, glyph-token boundaries,
  inferred word segmentation, and original plaintext spaces are separate
  targets. Original spaces cannot be reconstructed exactly because the
  encoder removes them.
- No Voynich folio has been decoded and no semantic claim is made.

## Self-audit

**Target-awareness:** The 17/36 and 19/36 probabilities are specified by
the pinned forward algorithm, not fitted to a Voynich statistic.

**Feature-destroying implementation:** None in this isolated respacing
module; full deck and ambiguity behavior is deliberately outside scope.

**Extrapolation:** No claim that this component makes the whole inverse
exact or improves Voynich decoding.

**Negative-result scope:** Not applicable; this is a component
implementation, not a manuscript test.

**Control behavior:** Exhaustive segmentation mass is expected to equal
1 for every string length. The test suite checks lengths 0–24.
