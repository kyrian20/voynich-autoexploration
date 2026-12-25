# Run 4 audit: forward round-trip is not blind inversion (2026-12-25)

## Verified execution

- Repository: `kyrian20/voynich-autoexploration`
- Branch: `research/naibbe-line-inverse-20261225`
- Commit: `94c9d4671f7c601199311025c6a64668d08ee715`
- Workflow run: [51747845824](https://github.com/kyrian20/voynich-autoexploration/actions/runs/51747845824)
- Conclusion: success
- Job: `inverse`, all steps completed successfully.
- Artifact: `naibbe-line-inverse-pilot`, ID `17833429486`, 4,038 bytes.
- Artifact digest: `sha256:798bcdae5670abc763b09b99c01ab8e1d7e7088266a7dd4c9a9cafccb70d95f3`

## Recovered test output

- `test_naibbe_full_forward_roundtrip.py`: 2 tests passed.
- `test_naibbe_actual_respacing_roundtrip.py`: 1 test passed.
- Existing inverse-helper tests passed.
- The artifact's full logs and `hashes.txt` were downloaded and inspected.

## What this establishes

The pinned source at upstream commit `5145f526b52741a6dca14201147f687e62c7162e` can:
1. construct the 78-card deck with the configured composition;
2. encrypt fixed chunks and recover those chunks when their emitted token boundaries are supplied;
3. run its actual random respacing path across four deterministic seeds, including deck recycling, and reproduce the internally captured chunks from the emitted tokens.

The respacing test normalizes the known plaintext first and captures the encoder's true chunk boundaries with a test wrapper. Its decoder receives the emitted token list, so boundaries are known to the test. This is an oracle-assisted forward-channel integrity test, not blind recovery from a concatenated glyph line.

## What this does NOT establish

- It does not infer token boundaries from a boundary-free ciphertext string.
- It does not recover the original deck permutation or hidden deck state from ciphertext.
- It does not measure exact word recovery.
- It does not validate the current 40-line Voynich inverse probe.
- It does not establish that the Voynich was encrypted by Naibbe.

The existing line-level inverse still uses aggregate per-token deck probabilities and resets its language model at line boundaries. Its 22/40 complete-path count remains an exploratory compatibility diagnostic only, not a Naibbe-integral fit statistic.

## Important implementation observation

The pinned upstream encoder's deck is used to select tables during forward encryption, but the reverse glyph catalogue maps an already-delimited token to possible plaintext readings. The official reverse mapping therefore does not itself solve line segmentation. The next implementation must build a line-level lattice over all possible token boundaries, preserve unigram/bigram and compound ambiguity, and score complete paths without exposing true boundaries to the decoder.

## Next falsifiable task

Create a separate blind-line control:
1. Generate Latin known-plaintext ciphertext with the pinned encoder and fixed seeds.
2. Keep the true chunk boundaries in a scoring-only file inaccessible to the decoder.
3. Concatenate emitted glyph tokens and independently apply deletion/insertion of inter-glyph spaces.
4. Decode the boundary-free line using a lattice over upstream reverse maps.
5. Compare uniform path sampling, deck-probability weighting, and a frozen training-only character model.
6. Report character edit error/exact recovery, glyph-boundary precision/recall/F1, and word-boundary/word-span metrics separately.
7. Train on one work and test on another author/work; do not use Cicero for tuning.

No new scientific experiment is counted by this audit. No Voynich folio or image was used as known plaintext. No translation is claimed.
