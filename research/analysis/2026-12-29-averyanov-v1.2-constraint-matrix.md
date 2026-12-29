# Averyanov v1.2: preregistered constraint matrix and replication priorities

Date of audit: 2026-12-29
Primary source: Vitaly Averyanov, *A Workshop Cipher*, public paper page (v1.2 dated 2026-10-20), https://voynich.site/paper-1-mechanism?lang=en
Replication package DOI: https://doi.org/10.5281/zenodo.21761191
Status: external preprint/model audit; NOT an experiment on the Voynich and NOT a decipherment.

## Why this audit

The paper is unusually useful because its own updated limitations enumerate measurable failures. We should not summarize it only by the abstract's joint-fit claim. The paper explicitly reports that its stack matches only approximately 5–6 of 7 targets, and identifies several remaining mismatches.

## Constraints explicitly reported by the paper

| Axis | Manuscript | Workshop stack / comparator | Interpretation |
|---|---:|---:|---|
| Positional excess of word form within line | Currier A +0.0118; B +0.0080 | stack +0.0007 | Only about 7% of target; a major unresolved discriminator. |
| Long-range Taylor exponent | 0.641–0.647 (transcription-dependent) | generator 0.545–0.562 | Systematic underfit across five window widths; not fixed by longer windows. |
| Consecutive line-opener dependence | MI 0.170 bits vs 0.060 null | about 9% of effect on preregistered seed; +0.003 average over eight seeds | Model resets boundary selection at each line; no mechanism couples successive lines. |
| Hapax-vocabulary growth slope | approximately -0.019 | stack -0.098; -0.085 with declared spelling noise | Manuscript's hapax fraction is nearly sample-size invariant; model's collapses with corpus size. |
| Inter-word sh→gallows association | +0.175 over control | +0.024, z≈0.02 | Not reproduced by this stack; however order-2 character-chain controls can reproduce it, so it is not discriminative by itself. |
| Word-type coverage | — | grammar covers 77.7% of tokens but only 36.4% of types | Tail coverage remains a structural limitation. |

The paper also notes that some apparent boundary and positional statistics depend strongly on the transcription unit: EVA characters, multigraph-aware glyphs, Currier alphabet and v101 can reverse positional entropy signs. Any replication must freeze the alphabet/transliteration unit before calculating metrics.

## Replication plan for this repository

1. Reproduce the public paper's v1.2 results from its pinned Zenodo package, without rewriting the author's scripts.
2. Record archive checksum, source commit/version, licences for each corpus and exact command lines.
3. Build a common-budget comparison with fixed train/test folios and seeds for:
   - bare Greshko Naibbe (pinned upstream commit 5145f526b52741a6dca14201147f687e62c7162e),
   - Averyanov workshop stack (only after licensing and source provenance are verified),
   - natural Latin and Italian texts from distinct works,
   - simple character-chain and self-citation nulls.
4. Keep model-selection folios disjoint from held-out folios; publish predictions and parameter files before evaluating held-out data.
5. Score jointly: static profile, lexical productivity/hapax slope, positional excess within lines, cross-line opener dependence, long-range Taylor exponent, and cross-word dependencies with matched positional controls.
6. Treat each shortfall as a separate falsifiable target. Do not repair one metric by tuning on held-out Voynich data.
7. Do not attempt plaintext recovery until a concrete key/encoder has passed the synthetic cross-author controls and its predictions are frozen.

## Interpretation

The v1.2 paper is a serious mechanism proposal, but its own results do not establish that the manuscript was made by this process. In particular, the positional-excess target is missed by roughly an order of magnitude, the long-range statistic is underfit, and line-to-line dependence is not modelled. The reported joint fit is therefore partial and approximate, not a simultaneous explanation of all known structure.

The paper's reported negative results against several null generators are useful hypotheses to reproduce, but they are not independent validation until the code/data package is rerun by this project and compared on a common preregistered split.

No new completed experiment is claimed in this note. This is an audit and a specification for the next executable test.
