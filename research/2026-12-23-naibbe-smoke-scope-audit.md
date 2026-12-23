# Naibbe pinned smoke audit — 2026-12-23

## Verified execution

- Workflow: `.github/workflows/naibbe-pinned-smoke.yml`
- Run: [51310823801](https://github.com/kyrian20/voynich-autoexploration/actions/runs/51310823801)
- Head commit: `87e7188483489bf5c177192eb3887dfb919a7945`
- Conclusion: `success`; one job, all seven substantive steps completed.
- Tests: 5 passed in 0.001 s.
- Artifact: `naibbe-pinned-source-51310823801`, artifact ID `17652722867`, ZIP SHA-256 `3bc1ba048276d74d30b78a313e3850bfe2ffd933876568e0213c248e98aa802c`.

## Source hashes emitted by the run

- `research/vendor/naibbe-v2-5145f526.py`: `8a28fc7677a9a117ad79e8060b42059eb17069bea58d82ccf7ef1f0747ea06b7`
- `research/vendor/naibbe-tables-5145f526.csv`: `4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec`

## What the tests establish

The suite verifies the 78-card deck composition and weights, loads the mapping catalogue and standard parameters, and checks a fixed sequence of chunks `["a","bc","de","f"]` against the emitted glyph tokens. The fixed-chunk test patches `respace_plaintext` to return those chunks, then checks that the selected unigram/bigram glyph mappings are uniquely invertible for this fixture.

## Critical limitation

This is **not yet an end-to-end Naibbe round trip**. The test bypasses the actual random respacing routine by mocking it, and reconstructs letters from the mapping catalogue after encryption. It does not test:
- recovery of chunk boundaries from a blind ciphertext stream;
- unknown card draws or key/sequence recovery;
- deletion of ciphertext spaces and resegmentation;
- restoration of original word spaces (which Naibbe removes);
- insertion/deletion noise without revealing its rate;
- uniform vs cryptographic vs linguistic inverse decoders;
- held-out author or folio evaluation.

The upstream description itself states that Naibbe removes original spaces, punctuation and capitalization; ciphertext word spaces are newly generated and do not correspond to plaintext word spaces. Therefore original word-level exact recovery is not a valid expectation without an additional model.

## Next falsifiable task

Implement a separately tested inverse for the actual emitted stream. Freeze all decoder parameters before evaluating held-out Latin works. Report character recovery, glyph-token boundary F1, and plaintext word-boundary recovery separately. First test zero-noise and known-seed round trips, then blind card/segmentation recovery, then unknown-rate space deletion/insertion. Do not use Cicero for tuning and do not evaluate Voynich folios until the blind control succeeds.

No EXP identifier is assigned: this file audits an existing CI test and does not report a new scientific experiment.
