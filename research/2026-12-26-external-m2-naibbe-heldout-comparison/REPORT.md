# External comparison: Zandbergen M2 versus Naibbe (2026-12-26)

## Status
External-evidence integration only. This is not a new experiment, does not receive an EXP number, and is not a decipherment.

## Public evidence checked on 2026-12-26
- René Zandbergen's M2 word-block model was presented at the University of Malta Voynich conference on 9 December 2026. Public overview: https://voynich.nu/wmod/index.html
- Simone Systems Research reports a provisional held-out comparison dated 11 December 2026: https://simoneresearch.com/research/voynich/lab/
- The comparison reconstructs Zandbergen's published block classes and freezes bands on odd folios before scoring even folios.
- Their provisional table reports Naibbe (Greshko), seed 1, failing all four M2 rows: valid blocks 0.903, acceptable 0.050, invalid 0.047, one-block words 0.692.
- The same page states that seven rare glyphs were initially mapped by best guess and that the corrected map has not yet been rerun. It also says the rows do not distinguish the stronger passing generators from the manuscript, and that copying manuscript words can pass some rows trivially.

## Interpretation
This is a useful external negative for the tested Naibbe implementation under this particular M2 block-class evaluation. It does not refute every Naibbe variant, does not establish that the manuscript is non-linguistic, and does not provide plaintext. The corrected glyph mapping remains an explicit unresolved reproducibility condition. Do not treat the reported seed-1 result as a multi-seed estimate.

## Relation to our work
Our pinned Greshko source remains `5145f526b52741a6dca14201147f687e62c7162e`, with contextual reference `aaf31b50f549b7f987a9c20e24f420c4656b7432`. Our blind inverse pilot is separately documented as a restricted unique-token 78-card marginal inverse, not full deck-state inversion. Do not merge its results with the M2 block-class scores.

The prior Cicero control remains limited to its stated 30 sections and does not measure plaintext word boundaries or any Voynich folio. No tuning on Cicero is authorized.

## Next falsifiable action
Obtain the corrected seven-glyph mapping and rerun the frozen M2 evaluation across multiple declared seeds, preserving the original seed-1 result. In parallel, prioritize the candidate-lattice full-state Naibbe inverse as a distinct implementation; compare 52- and 78-card conditions separately and freeze all settings before any reserved folio is opened.

## Sources
- Zandbergen M2 overview: https://voynich.nu/wmod/index.html
- Simone held-out comparison and stated limitations: https://simoneresearch.com/research/voynich/lab/
- Yale Beinecke manuscript description and undeciphered status: https://beinecke.library.yale.edu/beinecke/collections/beinecke-cipher-voynich-manuscript

## Audit
- No EXP number assigned.
- No new numeric experiment run by this repository in this change.
- No manuscript folio evaluated.
- No translation or decipherment claimed.
