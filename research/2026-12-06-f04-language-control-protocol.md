# F04 matched-language controls — frozen protocol, 2026-12-06

**Status: PROPOSED; not yet executed. Category: statistical discrimination. No EXP number assigned.**

## Question

Does the within-line versus eligible line-boundary word-length covariance contrast observed in ZL3b fall within what known Latin prose and Italian verse produce when their continuous word streams are laid out using the exact same P0 line lengths and invalid-slot masks?

## Frozen method

1. Use the existing strict-lowercase-ASCII parser and eligible P0 rows from `scripts/research/f04_line_composition_null.js`; retain its line boundary and invalid-slot rules.
2. Use `data/reference_corpora/latin/caesar_de_bello_gallico_latin.txt` and `data/reference_corpora/italian/dante_divina_commedia.txt`, whose identities are recorded in `data/reference_corpora/README.md`. Extract only the literary body between Gutenberg start/end delimiters and the indicated work title; tokenize alphabetic words (Unicode letters), case-insensitively. Record source hashes and token counts. Do not retain source lines, page wrapping, or punctuation as boundaries.
3. Assign the control words in source order to valid P0 slots in order; keep the exact Voynich P0 row lengths and invalid-slot masks. Use the first `N` words required by the mask; do not select a favorable passage.
4. Calculate within-line adjacent Pearson r, between-line Pearson r using the prior audit's eligibility rule, and Δr = within − between. Use identical pair counts and mask for both controls and Voynich.
5. For each control, run 1,999 independent within-line shuffles of word lengths over valid slots, preserving each generated line's exact word-length multiset, slot count, and invalid-slot mask. Seeds: 20261207 Latin, 20261208 Italian. Report observed contrast, null mean, 95th percentile, maximum and plus-one tail count. No hypothesis test across texts, no p-value interpretation for dependence across manuscript lines.

## Decision and limits

The comparison is descriptive. A control overlapping Voynich would show that this statistic is compatible with at least one known-language text under the matched layout; separation would not identify a cipher or a language. Latin is prose and Dante is verse, so genre is confounded with language. Results on two literary texts do not represent Latin or Italian generally. ZL3a/ZL3b/IT2a remain alternate transcriptions of one manuscript, not independent samples.

Before execution, expected interpretation is frozen: if either language's Δr reaches or exceeds Voynich's observed Δr, F04 cannot serve as a Voynich-specific discriminator against that control. If both are lower, that only motivates broader genre-matched controls; it is not evidence of decipherment. No external code is reused.
