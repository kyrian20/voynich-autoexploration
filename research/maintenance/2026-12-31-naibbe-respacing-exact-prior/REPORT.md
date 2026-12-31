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

A focused GitHub Actions workflow was added to master at
`7b1967bfadd890541842f6445202e9a0206d695b`. It runs the isolated test
suite on relevant pull requests and can also be started manually.

## Reproducibility

Run:
```sh
python -m unittest discover -s tests -p "test_naibbe_respacing_exact.py" -v
```

Source revision for the inverse under review:
`research/naibbe_stateful_inverse.py` at master blob
`8dc8baaa850353e5266908ea497e72e2e8450af1`.

## Result and status

Implementation and tests are committed to the research branch. The
workflow has been installed on master; the pull request must receive a
synchronizing update before a pull-request run can be expected. No test
is claimed as remotely passed until its Actions job completes.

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
