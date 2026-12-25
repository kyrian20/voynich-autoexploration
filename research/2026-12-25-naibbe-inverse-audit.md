# Audit: Naibbe line inverse pilot (2026-12-25)

## Recovered execution

- Workflow run: https://github.com/kyrian20/voynich-autoexploration/actions/runs/51710011653
- Run id: 51710011653; run number 3; conclusion: success.
- Head commit: 877153cf47b1e07a3875a2d9a332f4555c102b51.
- Artifact id: 17817569511; artifact digest: sha256:f0f8600450811fd1dbe6e4c64de8b80ab56ac70ab79a27a3a681a50e56d80290.
- Training corpus SHA-256: 026e9c30e84e2418936db5784c1857c30780066df0ae724c959846aac75b1e33.
- EVA ZL3b SHA-256: bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc.
- Pinned upstream reference: 5145f526b52741a6dca14201147f687e62c7162e.

## Observed output

The artifact reports 40 P0 lines, 362 EVA tokens before joining, and 1,546 glyph characters. It reports 22 lines with at least one complete inverse path and 18 with none. The inverse catalogue contains 24,239 emitted glyph-token types, of which 99 have multiple plaintext alternatives under this implementation. Counts of complete paths include both tokenization paths and plaintext alternatives; they are not counts of independent keys or deck sequences.

## Critical methodological limitation

The current inverse is not a full stateful inverse of Naibbe v2. The pinned upstream encryptor creates and shuffles a finite card deck, consumes cards sequentially, uses two consecutive deck draws for a bigram, and reshuffles when exhausted. The exploratory inverse instead assigns independent per-emission probabilities from aggregate CARD_WEIGHTS. It does not infer or track the deck permutation, deck index, reshuffle boundary, or the sequential card consumption that generated a ciphertext line. Its 'crypto' score is therefore an aggregate emission prior, not the likelihood of a complete Naibbe deck-state path.

The language Viterbi additionally uses Caesar character trigram likelihood and resets context at each line. It is an exploratory ranking heuristic, not a calibrated posterior. Therefore:
- 22/40 is only compatibility with this restricted emission catalogue and independent-prior approximation.
- 18/40 does not falsify full Naibbe v2; missing paths may arise from the approximation, transcription/normalization differences, or the model.
- Candidate strings must not be interpreted as plaintext or translation.

## Next falsifiable control

Before further Voynich interpretation, implement a known-plaintext synthetic control using the pinned original encryptor:
1. Generate Latin plaintext lines from an author/work held out from training.
2. Encrypt using the original sequential deck procedure with recorded random seeds and deck state.
3. Remove all ciphertext separators and apply the same inverse interface.
4. Evaluate separately: exact letters, glyph-token boundaries, respacing/word boundaries, and complete-path coverage.
5. Compare uniform, aggregate-card-prior, and a genuinely stateful deck-aware decoder.
6. Include insertion/deletion of spaces as separate noise conditions.
7. Freeze model settings before evaluating the held-out work.

Do not count this audit or the previous Voynich probe as a successful decipherment experiment. Keep master and frozen EXP records unchanged.
