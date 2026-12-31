# Protocol erratum 1: lag geometry and Naibbe state lifecycle

Date: 2027-01-01
Status: design correction issued before any experiment execution or holdout inspection.
Parent protocol commit: 9208eae4cb94b5c22fc7c944b007b1a67e90aea5.
This erratum supersedes the incompatible wording in the parent protocol; the parent is preserved unchanged.

## Why this correction is necessary

The parent protocol says both "for each line" and proposes lag bins 20–49, 50–99, 100–249, and 250+ tokens. Those distances cannot be evaluated within ordinary Voynich lines. Treating line-local windows as if they could support these lags would produce an empty or ill-defined primary test.

The pinned upstream Naibbe v2 implementation at greshko/naibbe-cipher@5145f526b52741a6dca14201147f687e62c7162e also does not intrinsically reset its deck at every manuscript line. `encrypt_naibbe` creates one shuffled deck per call, then recycles a fresh deck only when the current deck is exhausted. `respace_plaintext` removes all plaintext spaces and respaces the entire supplied string; it does not preserve original line or word boundaries. A line-reset control would therefore be a different, explicitly labelled variant, not the pinned forward cipher.

## Corrected primary units

- Primary sequence: ordered EVA token stream within each physical leaf, with line and paragraph membership retained as covariates.
- Lag bins: 20–49, 50–99, 100–249, and 250+ tokens are measured within a physical leaf only; no pair may cross a leaf boundary.
- Line boundaries are not barriers for the primary long-range recurrence statistic. Report a separately predeclared within-line short-lag analysis (lags 1–9) and across-line analysis (pairs crossing at least one line boundary).
- Paragraph boundaries are retained and stratified; a sensitivity analysis excludes pairs crossing paragraph boundaries.
- Recto/verso are separate physical leaves unless a documented codicological argument establishes a continuous sequence. Do not join them by default.

## Corrected Naibbe control lifecycle

- One call to the pinned `encrypt_naibbe` is made per declared source unit (the source unit and its hash are recorded); deck state persists across all respaced tokens in that call.
- Deck recycling occurs only on exhaustion, exactly as upstream. It is not reset at every Voynich line.
- Original plaintext spaces are removed; the 17/36 unigram and 19/36 bigram respacing process is applied to the continuous space-stripped source, with the final singleton forced.
- The resulting ciphertext glyph-token sequence is mapped to target line geometry only after encryption, using a deterministic, preregistered partition by observed glyph counts per line. This mapping does not claim that original plaintext word boundaries or original spaces were recovered.
- A separate artificial line-reset Naibbe variant may be included only as a labelled ablation, never as the pinned Naibbe result.

## Corrected permutation null

The parent protocol's proposed permutation strata "physical leaf × Currier × hand × line-position decile × token-frequency bin" cannot simultaneously preserve each line's token counts and create meaningful 20+ token lag permutations if applied line-locally.

For the primary statistic, permutations operate on token positions within a physical leaf, restricted by Currier, hand, paragraph membership, line-position decile, and predeclared token-frequency class. Preserve the observed token counts and the number of tokens per line. The implementation must document exactly how constrained swaps satisfy both conditions; if the constraints leave fewer than the preregistered minimum effective permutations, report the test as underpowered rather than relaxing strata after inspecting results.

Uncertainty is estimated by resampling physical leaves, not token pairs. Exact EVA forms and functional-sign classes remain separate outcomes. ZL3b is primary; IT2a is a sensitivity transcription of the same leaves, not an independent sample.

## Decision and audit trail

All other controls, held-out-leaf rules, 99% null interval, and no-descipherment interpretation from the parent protocol remain in force unless explicitly superseded here.

This erratum changes no EXP scripts, no EXP numbering, and no frozen data. It records a design correction before execution. Implementation must first pass synthetic positive/negative controls and a geometry-preservation audit. Only then may a manifest be frozen and the holdout opened.
