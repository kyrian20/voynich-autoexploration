# Naibbe v2 exact respacing prior — 2026-12-31

Added an isolated respacing prior and exhaustive tests on branch
`research/naibbe-respacing-exact-prior-v2`.

The pinned forward uses `RESPACING=17`: each stochastic one-letter
chunk has probability 17/36, each two-letter chunk 19/36, and a final
single remaining character is emitted deterministically. Every earlier
chunk remains a stochastic decision. The exhaustive test enumerates all
segmentations for lengths 0–24 and requires total mass 1.

Reproduce with:
```sh
python -m unittest discover -s tests -p "test_naibbe_respacing_exact.py" -v
```

## CI history

- Master push run 52923933666 failed because the workflow was initially
  triggered on master before the test file existed there: 0 tests ran,
  exit code 5. This is a workflow configuration failure, not a scientific
  negative. The workflow was changed to pull-request/manual triggers.
- PR run 52924050501 ran all seven tests. Six passed; one failed because
  the test incorrectly assigned probability 17/36 to the entire path
  `a | bc`. The correct path probability is
  `(17/36) × (19/36)`: both chunks are stochastic because two letters
  remain after the first decision. The final-singleton path `ab | c`
  has probability 19/36 because only its last singleton is forced.
- Corrected assertion committed as
  `56874f488f7788599907b77e8188531f35102762`.
- Corrected PR Actions run **52924173552** completed successfully:
  job `exact-respacing`, all 7 tests passed (0.908 s). No artifacts
  were configured or published. The separate Voynich Check for the
  same PR commit is run 52924173608; it was still running at last check.

## Limitations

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
that zero tests were present on that commit. The first PR run exposed an
incorrect test expectation, not a code defect in the probability formula.
Both failures are retained and scoped narrowly.

**Control behavior:** Total segmentation probability must equal 1 for
each length 0–24; exact enumeration is the control.
