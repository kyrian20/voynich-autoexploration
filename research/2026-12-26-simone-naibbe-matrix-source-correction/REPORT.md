# Public-source correction: Simone lab matrix versus M2 four-row excerpt (2026-12-26)

## Purpose
Correct an over-compressed interpretation in the prior external M2/Naibbe note. This is a source audit, not an experiment and receives no EXP number.

## Current source checked
Simone Systems Research, "Explanation lab", checked 2026-12-26:
https://simoneresearch.com/research/voynich/lab/

The live matrix has 10 properties. Its row "Naibbe cipher, the author's own encryption" is:
- Length link: fail
- Line start: fail
- Opener table: fail
- Line end: fail
- Sheet: fail
- Section: fail
- Currier A/B: fail
- Word shape: fail
- Vocabulary: fail
- Negatives: pass
Total: 9 properties failed.

The page says the checker is run by the author's AI agents and is not peer-reviewed. The matrix describes 42 versions in 14 families. The manuscript's three transcriptions are used as controls.

## Reconciliation with the previous note
The previous repository note quoted a separate four-row provisional block-class comparison attributed to Simone's December 11 lab material (valid 0.903, acceptable 0.050, invalid 0.047, one-block 0.692). That is not the same as the live 10-property matrix. It must not be summarized as "4 of 4 M2 tests failed" without identifying the four-row subset and its version/date. The two tables measure different properties and should remain separate.

The live 10-property result is stronger as a negative for the tested Naibbe implementation, but it remains an externally reported AI recomputation, not an independent peer-reviewed replication and not a universal refutation of all Naibbe variants.

## Additional recent external constraint
Chunaev (arXiv:2612.21159, submitted 2026-12-13) reports that Naibbe applied to Latin shares both local copy-transform patterns observed in Voynichese. This is a caution against treating those patterns alone as evidence against Naibbe. The paper compares EVA and v101, which encode the same manuscript; their agreement is a transcription sensitivity check, not independent manuscript replication.

## Required next action
For any future comparison, archive the exact dated matrix snapshot and the separate four-row M2 block table, including checker version, glyph map, seed, input hashes, and scoring definitions. Re-run only after the seven-glyph mapping correction is available; preserve the original seed-1 output. Do not tune against reserved folios.

## Scope and claims
- No new EXP.
- No manuscript plaintext recovered.
- No folio newly evaluated by this repository.
- No license or source package downloaded in this audit.
