# F04 matched positional null — exploratory audit (2026-12-29)

Status: exploratory local JavaScript computation; **no EXP ID**, no decipherment claim.

## Repository and source
- Source: `data/transcriptions/eva_zl3b.txt`
- Git blob SHA: `2a4533ab9bdfa85db9bad602d590978953055df1`
- Parser reference: `scripts/ivtff_lossless.py` (the present audit uses a simplified barrier parser, not the full validator).
- Reproduction script: `research/maintenance/f04_matched_positional_null_2026-12-29.js`
- Script blob SHA: `2f8b8c3b91ff8200174c9e358f2cf56162a5793e`
- Command: `node research/maintenance/f04_matched_positional_null_2026-12-29.js`

## Design
P0 loci only. Glyph-run lengths were extracted as tokens; full stops separate words but do not break a segment. Commas, drawing markers, comments, alternatives, ligatures, high-ASCII annotations, unreadables, continuations and other non-glyph symbols are treated as hard barriers. For the matched null, token lengths are shuffled among slots sharing folio, coarse line-position tercile (early/middle/late), segment-length class (short/medium/long), and within-segment decile. This preserves coarse positional distributions while disrupting local adjacency. Seed 20261229; 2,000 permutations.

## Results
- Folios: 203
- Token slots: 34,437
- Adjacent within-segment pairs: 26,494
- Matched strata: 9,231
- Observed Pearson correlation: 0.13038609239729226
- Matched-null mean: 0.06512569990517618
- Extreme permutations: 0/2,000
- Empirical two-sided p with +1 correction: 0.0004997501249375312

For comparison, the earlier F04 audit used a less position-matched within-segment shuffle and reported r=0.130386 with null mean 0.068416 and p=0.000200 (5,000 permutations). The observed statistic is identical; the more restrictive coarse-position null raises the null mean and the empirical p-value, but the association remains above this particular null.

## Interpretation and limitations
This is a more demanding exploratory control, not a registered experiment. It suggests that coarse folio/line/segment-position composition does not by itself explain the observed within-segment length covariance. It does **not** establish linguistic structure, word meaning, copying, or a decipherment. The position bins are coarse; one transcription is used; the parser is simplified; no independent transcription or hand-specific replication is included; the null does not fully model all manuscript layout dependencies. The permutation p-value is bounded by the 2,000 replicates.

## Next falsifiable check
Repeat with a full IVTFF parser and independently implemented transcription; refine positional matching (exact line rank/segment rank and hand where reliable), then compare the same statistic against matched controls from non-Voynich line-based corpora. Keep vertical adjacency as a separate outcome. Do not assign an EXP ID until the historic register is reconciled.
