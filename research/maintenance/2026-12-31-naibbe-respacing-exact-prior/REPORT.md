# Naibbe v2 exact respacing prior — 2026-12-31

Added an isolated respacing prior and exhaustive tests on branch
`research/naibbe-respacing-exact-prior-v2`.

The pinned forward uses `RESPACING=17`: each stochastic one-letter
chunk has probability 17/36, each two-letter chunk 19/36, and a final
single remaining character is emitted deterministically. The tests
enumerate all segmentations for lengths 0–24 and require total mass 1.

Reproduce with:
```sh
python -m unittest discover -s tests -p "test_naibbe_respacing_exact.py" -v
```

The focused Actions workflow is on master and runs for relevant PRs or
manual dispatch. The first workflow run on master failed because the
test module was not present on master yet (0 tests discovered, exit 5).
That run is preserved as a configuration failure, not a scientific
negative. This PR is based on the subsequent workflow-only master
revision so the pull-request job can execute against the test files.

Limitations:
- This component is not integrated into `decode_stream` or
  `bigram_paths`.
- The current inverse still uses `retry_cap=4`, not the forward's
  `MAX_BIGRAM_RETRIES=10000`.
- Deck resets, ambiguity rejection, and the exhaustion fallback (emit
  the final attempted bigram after all retries) still need exact
  stateful modeling.
- Letter recovery, glyph-token boundaries, inferred word segmentation,
  and original plaintext spaces are separate metrics. Original spaces
  are erased by the encoder and cannot be recovered exactly.
- No Voynich reading or decipherment is claimed.

## Self-audit

**Target-awareness:** Probabilities are copied from the pinned forward,
not fitted to manuscript statistics.

**Feature-destroying implementation:** None in the isolated segmentation
prior; deck/ambiguity behavior remains explicitly outside its scope.

**Extrapolation:** No claim that this component makes the whole inverse
exact or improves Voynich decoding.

**Negative-result scope:** The initial master push CI failure means only
that zero tests were present on that commit; it says nothing about the
algorithm. The workflow was narrowed to PR/manual triggers.

**Control behavior:** Total segmentation probability must equal 1 for
each length 0–24; exact enumeration is the control.
