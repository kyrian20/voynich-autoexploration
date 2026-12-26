# Naibbe-class workshop model: independent status audit (2026-12-26)

**Status:** literature audit only. Not an experiment, not a reproduction, and not a decipherment.

## Current public claims checked

1. The Voynich Studies project page, updated 23 December 2026 (https://voynich.site/?lang=en), now states that its Paper I model generates the measured writing procedure using a Naibbe-class verbose table procedure plus workshop scribal habits. It explicitly leaves open whether meaningful plaintext exists and says no plaintext word is read.
2. The same page records a negative result dated 8 November: none of 122 measures distinguished Latin passed through its model from a letter-level Markov text; a rule-based gibberish generator reportedly described held-out pages better. It also reports that even with the true key, an honest decoder recovered 81% of letters in the then-current model (94% in an earlier version), with line-edge processing losing information.
3. Chunaev (arXiv:2612.21159, 13 December 2026; https://arxiv.org/abs/2612.21159) reports that Naibbe applied to Latin shares copy-transform signatures observed in Voynichese. This shows those signatures alone cannot reject a Naibbe-class mechanism; it does not establish a meaningful plaintext or identify the exact pinned implementation used here.
4. The project’s pinned Greshko implementation remains commit `5145f526b52741a6dca14201147f687e62c7162e`; contextual reference remains `aaf31b50f549b7f987a9c20e24f420c4656b7432`. Do not conflate a broad “Naibbe-class” workshop model with byte-for-byte reproduction of this pinned implementation.

## Reconciliation and implications

- There is no contradiction between “a Naibbe-class procedure can reproduce writing-form statistics” and “a meaningful Latin plaintext has not been recovered.” The former is a generative-mechanism claim; the latter concerns semantic/linguistic recoverability.
- Chunaev’s copy-transform result is compatible with the mechanism claim but is not a key-recovery test.
- The reported 81% true-key recovery is a major caution: a decoder that loses information under the model’s own known key cannot be assumed to recover natural plaintext reliably. The precise version, data, and code need independent pinning before comparing the percentage with the Greshko commit.
- The project’s previously recorded strong Naibbe joint-fit failure must remain in force unless a preregistered, reproducible test on the pinned version and held-out controls overturns it.
- Do not use M2 word-block substitutions as a glyph-to-letter key. Do not infer word meanings from a high structural fit.

## Next discriminating work

1. Retrieve and pin the Paper I Zenodo v1.2 replication package and its licence/commit/file hashes; compare its implementation with Greshko’s pinned commit.
2. On one language only, freeze a new-author Latin train/test split. Generate ciphertext using the pinned Greshko implementation, then evaluate uniform, cryptographic-letter weighting, and linguistic weighting with identical windows and parameter budgets.
3. Report separately plaintext-letter recovery, glyph-boundary recovery, and word-boundary recovery under controlled space insertion/deletion.
4. Only after synthetic controls pass, freeze predictions and evaluate a physical-leaf holdout. Never tune on Cicero or open reserved folios early.

## Reproducibility

- Sources: URLs above; public project page last updated 23 December 2026; Chunaev preprint dated 13 December 2026.
- No new numerical experiment was run in this audit.
- No frozen EXP, transcription, or Naibbe source was modified.
- No independent decipherment or plaintext phrase is established.
