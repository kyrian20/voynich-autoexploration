# Competitive replication protocol: Chunaev copy-transform and joint spatial/line signatures

**Status:** preregistration only; no experiment has been run and no EXP number is assigned.
**Date:** 2027-01-02
**Base commit:** 4490aa8542bd8ff8b13792109a7a96ceb51c9ee0
**Primary source:** Petr Chunaev, *Unsupervised Copy-Transform Rule Mining for the Voynich Manuscript: Quantitative Comparison with Natural-Language Baselines*, arXiv:2612.21159v1 (submitted 2026-12-13), https://arxiv.org/abs/2612.21159.
**Scope:** independent implementation and competitive test; do not copy source code or treat EVA/v101 as independent witnesses.

## 1. Why this is a new test

Chunaev reports elevated held-out edited-copy responsibility in unrestricted EVA/v101, but the segment-partitioned result is elevated only for EVA; v101 falls within the natural-language range. The paper also reports that Naibbe Latin has substantial edited-copy responsibility (0.309 at BO=2; 0.300 at BO=3), so edited copying alone is explicitly non-discriminative for cipher versus manuscript. Its copy surrogates overproduce a spatial keyword-clustering statistic by factors 1.8–3.7 and show lower copy responsibility at line edges than line interiors.

This replication therefore tests a **joint signature**, not a copy-transform score in isolation.

## 2. Source claims to reproduce before extending

Freeze source version to arXiv:2612.21159v1 and report the following separately for BO=2 and BO=3:
- exact-copy responsibility;
- edited-copy responsibility;
- background responsibility;
- held-out explanation-score gain (label it an explanation score, not a normalized token likelihood);
- edit-position shares (initial/medial/final);
- folio beginning-versus-end contrast;
- line-initial and line-final versus line-medial contrasts;
- spatial keyword-clustering statistic.

Reference values to check against the paper include unrestricted EVA/v101 exact+edit held-out mass 0.743/0.692 at BO=2; Naibbe edited mass 0.309/0.300 at BO=2/3; segment-partitioned EVA edited mass 0.184/0.147 and v101 0.088/0.070 at BO=2/3. These are reproduction targets, not acceptance thresholds and not independent evidence.

## 3. Data units and independence

- Use the repository's pinned IVTFF/EVA corpus and a separately sourced v101 transcription with source, version, licence, and SHA-256 recorded.
- EVA and v101 encode the same manuscript. Treat them as representation-sensitivity analyses, never as independent samples or as two votes.
- Primary resampling and holdout unit is the **physical folio**, not a token, line, sampled window, or transcription.
- Keep physical folio, side, Currier label (from IVTFF metadata only), hand, section/topic, paragraph, and line identifiers in the analysis table.
- No candidate source window may cross a physical folio, paragraph, or line boundary in the confirmatory analysis. Also run a clearly labelled unrestricted reproduction mode to quantify the effect of cross-segment windows.
- Do not use manuscript images as known plaintext or use botanical/astronomical labels as lexical cribs.

## 4. Controls

All controls must pass through the same tokenization, line segmentation, candidate filtering, fitting, and evaluation code.

1. Natural Latin: at least two authors/works; train/tune on one author and hold out another author and a distinct work. Do not reuse Sallust as the sole test.
2. Naibbe controls: encrypt the same Latin training/test texts with the pinned forward implementation greshko/naibbe-cipher@5145f526b52741a6dca14201147f687e62c7162e, context aaf31b50f549b7f987a9c20e24f420c4656b7432. Preserve line boundaries and fresh-deck-per-line resets. Original spaces are not recoverable; score letters and glyph/word-boundary proxies separately.
3. Natural-language negative controls: within-line token shuffle and 200-token block shuffle, with segment IDs handled exactly as preregistered; report when windows would otherwise cross artificial joins.
4. Procedural comparator: a fixed Timm-style copy/self-citation generator if source/licence and implementation can be audited. Otherwise mark this arm unavailable rather than substitute an improvised generator.

No model is selected or tuned on Voynich test folios.

## 5. Two fitting regimes

**A. Source-reproduction regime.** Reproduce the paper's corpus-specific window/complexity selection, background orders, candidate filters, and segment definitions as closely as the published description permits. Document every unavailable detail. This is descriptive reproduction, not the primary discrimination test.

**B. Confirmatory shared-configuration regime.** Freeze one common candidate window, edit bounds, background order, complexity penalty, and fitting schedule using only the Latin training and Naibbe training controls. Use the same settings for natural Latin holdout, Naibbe holdout, and Voynich. Do not optimize each corpus independently. If one common setting cannot be selected without inspecting Voynich, report the preregistration failure and do not proceed to the confirmatory score.

The paper's explanation objective conditions on observed targets and uses target-dependent candidate sets/normalizers. Preserve it for reproduction, but add a separate normalized held-out predictive score with candidate generation and all parameters frozen on training data. Never conflate the two.

## 6. Joint statistic and primary hypothesis

Predefine three standardized components, with all means/scales estimated only from training-control data:
- **C — copy-transform:** held-out edited-copy responsibility and normalized predictive gain, with exact-copy mass reported separately.
- **S — spatial organization:** the paper's spatial keyword-clustering measure, computed on folio/section assignments without selecting keywords on held-out Voynich folios. Report both the raw statistic and its residual relative to the copy-generator controls; Chunaev reports that fitted copy surrogates over-cluster keywords.
- **L — line-edge organization:** line-medial minus line-initial and line-final copy responsibility, plus folio-end minus folio-start as a secondary contrast. Estimate uncertainty by physical-folio bootstrap.

The primary joint distance is the predeclared covariance-adjusted distance of (C,S,L) from the natural-Latin and Naibbe control distributions. Fit calibration and covariance on control-training data only. Evaluate held-out Latin and Naibbe first; then compute the Voynich statistic once. Report all three components, covariance, calibration, and distance. No post-hoc weights or thresholds.

**Hypothesis:** the joint vector will separate held-out natural Latin from Naibbe under this fixed channel and will place the Voynich outside the Naibbe control envelope in a direction consistent across EVA/v101 sensitivity views. If Latin and Naibbe do not separate, or the Voynich result changes materially with representation/segmentation, the proposed discriminator fails. A separation does not imply decipherment or prove any historical production mechanism.

## 7. Statistical protocol

- Hold out complete physical folios for Voynich; hold out complete author/work units for natural language.
- Bootstrap physical folios (not tokens) and report percentile and BCa intervals where supported.
- Use predeclared permutation strata: Currier × hand × section, with no cross-folio token mixing. Report sparse strata and effective number of folios.
- Apply Holm correction only to the explicitly listed secondary contrasts; the joint statistic is the sole primary endpoint.
- Report all attempted settings, negative results, convergence failures, and effective sample sizes.
- Keep exploratory unrestricted windows separate from confirmatory segment-contained windows.
- Do not treat 199 Monte Carlo surrogates as zero tail probability; report finite-sample resolution.

## 8. Falsification and stop rules

The joint discriminator is rejected or left unvalidated if any of the following occurs:
1. It fails to distinguish held-out natural Latin and Naibbe under identical preprocessing and fixed parameters.
2. The result depends on corpus-specific parameter selection or windows crossing folio/paragraph/line boundaries.
3. EVA and v101 sensitivity views disagree in direction beyond their folio-bootstrap uncertainty.
4. The spatial component disappears under a preregistered folio-held-out calculation or is explained by hand/section/Currier composition.
5. The line-edge effect is not reproduced in controls or is explained by token availability/line length.

After two blocked cycles, switch to another falsifiable priority rather than repeating audits.

## 9. Provenance, licensing, and limitations

- Paper: arXiv:2612.21159v1; full text consulted 2027-01-02. It reports its own code/data at https://gitlab.com/aipetr/markov_rule_mining. Access and licence for that bundle have not yet been verified; this protocol does not copy or redistribute it.
- Naibbe forward: pinned commit and context above; preserve the upstream modified-MIT notice and citation requirements.
- Transcriptions and comparison corpora: retain their own source/licence records and hashes. Do not infer a licence from repository presence.
- This document is a preregistration only. It contains no new measurements, no run, no result artifact, and no decipherment claim.