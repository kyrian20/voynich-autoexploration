# F04 line-composition-preserving null — 2026-12-06

**Status: exploratory, positive against this conditional null only. Category: statistical discrimination.** This is a new contrast following the barrier/position audit; it is not an exact reproduction of Simone's F04 and does not decode text. One cycle is logged in this category. The repository does not record enough prior cycle categories to reconstruct a position in the agreed 20-cycle allocation, so no cumulative percentage is claimed.

## Question and protocol

Does adjacent word-length covariance within P0 lines exceed what the exact length inventory of each line alone can produce? The earlier F04 audit found within-line Pearson r=0.16948 and between-line r=0.01350 after repairing barriers and locus continuity, but its position-stratified control did not preserve each line's composition.

Before this calculation, the null was fixed as follows: independently permute valid word lengths among the valid slots of each P0 line, keeping each line's exact multiset, slot count, and invalid-slot mask fixed. Recompute the contrast Δr = within-line adjacent Pearson r − eligible between-line Pearson r. Use 1,999 draws with the linear-congruential generator and seed 20261206. Eligible between-line pairs require consecutive P0 loci on the same page, a `+P0` current line, valid endpoint words, and no explicit paragraph/end marker under the prior audit's parser. The tokenizer remains strict lowercase ASCII; commas and illustration gaps are barriers, and this is not a full IVTFF parser.

## Result

Source: `data/transcriptions/eva_zl3b.txt`, SHA-256 `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`.

| Measure | Observed | Line-composition null |
|---|---:|---:|
| Within-line adjacent pairs | 27,594 | — |
| Eligible between-line pairs | 2,857 | — |
| Within-line r | 0.169475 | — |
| Between-line r | 0.013498 | — |
| Δr | 0.155977 | mean 0.030518; 95th percentile 0.061884; maximum 0.106280 |

None of the 1,999 randomized deltas equaled or exceeded the observed Δr; the plus-one Monte Carlo tail estimate is 0.0005. The randomized lines preserve their individual length inventories, so this contrast is not explained by line-level length composition alone under this specific exchangeability scheme. The overlapping adjacent pairs, within-manuscript dependence, exploratory selection of the metric, and simplified parser mean this tail estimate is not a confirmatory significance claim.

## Interpretation and limits

The residual adjacency association is a useful candidate constraint for comparing language, cipher, and generative models. It does not show what any word means, establish that the source is natural language, or recover plaintext. The main live risk is that position-specific length patterns within lines, transcription conventions, or other unmodeled dependencies contribute to the residual. The local Librarian knowledge base described in SOUL.md is absent in this environment; the prior-work check therefore used the repository register, prior F04 reports, and the dated external-integration notes only. ZL3a and IT2a would be transcription-robustness checks on the same manuscript, not independent samples. Next: freeze this same statistic and null, evaluate it on verified Latin and Italian controls with line lengths matched to the Voynich distribution, then test on a held-out quire grouping; keep cipher/generator controls at a matched tuning budget.

## Reproduction

Run from the repository root:

```sh
node scripts/research/f04_line_composition_null.js data/transcriptions/eva_zl3b.txt 1999
```

Script SHA-256: `c1daf76a89ec58b541454c7af7899389207e181d71e34e6f9440f2ba530057bf`. No external code or data was copied or executed. No EXP number was assigned while numbering remains frozen.

## Self-Audit

**Target-awareness**: No model parameter or mapping was calibrated to a Voynich metric. The P0 population and F04 statistic were selected to continue the existing exploratory audit, so the result is conditional on that prior selection and is not preregistered.

**Feature-destroying implementation**: The null intentionally destroys the ordering of word lengths within each line while preserving the feature's line-level inventory. It also retains invalid-slot positions. This is appropriate for the stated conditional question, but cannot rule out positional or parser effects.

**Extrapolation**: No claim extends beyond the one corpus, parser, metric, and randomization scheme tested; no range over alternative tokenizers, folio groupings, or languages was tested.

**Negative-result scope**: N/A; this is a positive contrast against one null, not evidence for a decipherment.

**Control behavior**: I expect the within-line minus between-line r contrast to be smaller after reordering lengths within each line, because this preserves line composition while removing observed local order. The control actually produced mean Δr=0.030518, 95th percentile 0.061884, maximum 0.106280, all below observed Δr=0.155977. This supports a residual adjacency effect under the declared null; overlapping pairs and exploratory selection prevent a confirmatory p-value interpretation.
