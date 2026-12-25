# External codicological update: singulion structure (2026-12-25)

**Status:** literature audit / design implication only; not an EXP and not a decipherment result.

## Source

Colin Layfield and Lisa Fagin Davis, “Singulion Structure and the Voynich Manuscript,” *Digital Medievalist* 19 (2026), DOI: https://doi.org/10.4000/16k0a. Open-access article PDF: https://ic.unicamp.br/~stolfi/voynich/docs/2026-layfield-davis-2331.pdf.

The paper compares page/bifolium/quire similarity patterns using latent semantic analysis (LSA), with the Aberdeen Bestiary and *Speculum Humanae Salvationis* as known-text controls. Its principal analysis focuses on quires 13 and 20 (biological/balneological and marginal-star sections); it reports a pattern interpreted as compatible with sequential, un-nested bifolia (“singulions”). It also explores hypothetical reorderings of bifolia in those quires by maximizing transition similarity. For example, it reports improved facing scores under selected permutations (Q13: 0.461 to 0.517; Q20: 0.438 to 0.526).

## Scope and cautions

- This is a codicological/LSA hypothesis about physical organization, not a reading of Voynichese and not evidence for a particular cipher.
- The reported reorderings are optimization over candidate permutations, not independent proof that the proposed order is historically correct.
- The article itself distinguishes sections: botanical quires 1–8 are described as inconclusive; Q13 and Q20 are the main tested cases. Do not extrapolate their result to the entire manuscript.
- A public discussion quoting Lisa Fagin Davis (7 Dec 2026) says the authors computed all page-pair similarities and that some exterior-conjoint values differ sharply from interior ones; she also says the data/code were still being prepared for release at that time. Treat forum discussion as provisional until the data are published and independently inspected.

## Consequences for this repository

1. Preserve all prior folio-order analyses and results; do not rewrite historical assignments.
2. Any new sequential/vertical dependency analysis should pre-register two distinct units: (a) within-paragraph/within-page adjacency, and (b) between-page or between-bifolium transitions. Do not pool them.
3. For sections with a proposed bifolium/singulion structure, report results under both current quire order and the paper's proposed bifolium sequence, but only after independently reconstructing and validating the physical mapping.
4. Use matched controls and a permutation null that preserves section, scribe/Currier where known, page position, and candidate bifolium grouping. Avoid selecting a best order and evaluating it on the same similarity statistic without a held-out criterion.
5. The 2026-12-25 line-boundary pilot is paragraph-internal; this paper does not invalidate its local adjacency counts. It does strengthen the warning that cross-page/vertical sequence claims require explicit codicological grouping.

## Next reproducible task

Acquire the article's supplementary page-pair matrix, code, and validated bifolium map when publicly released. Until then, create no EXP from the reported permutation maxima. A future replication should first reproduce the known-manuscript controls, then freeze the page-pair metric and candidate permutations before testing the Voynich.
