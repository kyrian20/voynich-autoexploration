# Critical appraisal and replication plan: Chunaev copy-transform mining (2026-12-25)

## Why this paper matters

Petr Chunaev, “Unsupervised Copy-Transform Rule Mining for the Voynich Manuscript: Quantitative Comparison with Natural-Language Baselines” (arXiv:2612.21159, submitted 13 Dec 2026), is a recent, directly relevant computational study. It provides a measurable mechanism-level hypothesis rather than a proposed translation.

Paper: https://arxiv.org/abs/2612.21159

Reported headline results (as stated in the preprint abstract):
- 84 active rules in unrestricted EVA and 69 in v101.
- Edited-copy responsibility on held-out data: 34.7% EVA and 24.5% v101, versus 1.5–8.9% in eleven natural-language texts.
- Word-internal edits account for 49.6% and 48.1% of edit weight.
- Both contrasts persist with trigram backgrounds and a derived stroke-code representation.
- Naibbe ciphertext shares both patterns.
- Three surrogate families are tested; the copy simulations overproduce one spatial keyword-clustering statistic.

These findings are evidence for an unusually strong local copy/transform pattern under the paper's scoring model. They do **not** show that Voynich tokens are words, that edits are scribal copying events, that the text has no semantics, or that any plaintext can be recovered.

## Important caveats from the paper itself

1. The fitted objective is an explanation score, not a normalized token likelihood. Its responsibilities are not calibrated rates of historical copying.
2. Candidate sets and source normalizers depend on the observed target.
3. Only unrestricted EVA and v101 receive parameter bootstraps; intervals do not include uncertainty from initial rule discovery.
4. Long corpora are assembled from deterministic spaced blocks; unrestricted windows can cross folio and paragraph boundaries.
5. The holdout's independence from configuration selection on the uncapped source is not established.
6. Source-specific window and complexity settings improve detection but confound pure cross-source comparisons. A shared-configuration comparison is explicitly future work.
7. EVA and v101 encode the same manuscript; their agreement is robustness to transcription, not independent replication.
8. The auxiliary Curve-Line representation is derived from EVA, not independent palaeographic evidence.
9. The paper explicitly says its measures do not identify meaning, intent, or authorship.

## New work proposed for our repository

Do not immediately accept the paper's conclusion or simply reproduce its headline numbers. Run a small, auditable independent replication with the following staged design:

### Stage A — input and transcription audit
- Pin exact ZL3b EVA and v101 source commits/checksums.
- Preserve folio, line, paragraph, Currier class, hand, and uncertain-space metadata.
- Report both strict tokenization and a sensitivity view that does not treat every blank as a word boundary.
- Confirm that alternative readings and multi-character EVA sequences are handled consistently.

### Stage B — independent implementation checks
- Implement the one-block edit signature from the paper using LCP/LCS, with explicit tests for insertion, deletion, substitution, exact copy, prefix, medial, and suffix changes.
- Unit-test against hand-calculated examples and randomized strings.
- Verify that no candidate crosses a folio, paragraph, or line boundary in the primary analysis; then add separate, explicitly labelled wider-window conditions.
- Separate rule discovery, parameter selection, and held-out evaluation by contiguous folio groups, not random tokens.

### Stage C — controls that can falsify the effect
Use identical tokenization and one shared parameter configuration across:
- Voynich EVA and v101 (robustness only);
- natural-language corpora from multiple languages and genres;
- Naibbe ciphertext with its known plaintext;
- Timm self-citation output;
- block-shuffled and token-Markov surrogates;
- a copy-transform synthetic positive control.

Report, per corpus and held-out folio/block:
- exact-copy mass separately from edited-copy mass;
- edit position (initial/medial/final);
- edit type and rule inventory;
- held-out score gain;
- uncertainty including rule-discovery resampling;
- sensitivity to window size and tokenization;
- spatial keyword clustering and vocabulary concentration.

### Stage D — interpretation gates
- If the Voynich effect disappears under shared settings, boundary-respecting windows, or alternate tokenization, classify it as configuration-sensitive.
- If it survives, conclude only that local copy-transform structure is unusually strong relative to the tested controls.
- Do not infer hoax, language, cipher, semantic content, or translation from this result alone.
- Only after independent replication should we test whether copy-transform rules correlate with scribal hand, Currier class, illustration section, or codicological units.

## Relationship to our Naibbe work

The Chunaev preprint reports that Naibbe ciphertext shares some copy-transform patterns. This is a reason to compare the mechanisms directly, not to assume Naibbe generated the Voynich. Our current Naibbe inversion pilot remains unvalidated: 22/40 Voynich lines had a complete inverse path and 18/40 did not; the independent-author simplified control recovered letters but failed word segmentation. These earlier results must remain separate from this replication.

## Decision

**Priority change:** pause expansion of the current Naibbe inverse pilot. First perform the bounded, shared-configuration copy-transform replication above. It is currently the more promising route to a falsifiable and measurable advance. No claim of decipherment is warranted.
