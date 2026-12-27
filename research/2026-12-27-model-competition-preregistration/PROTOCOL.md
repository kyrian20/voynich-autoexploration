# Preregistered model-competition phase: Naibbe vs message-preserving vs visual-combinatorial models

Date: 2026-12-27
Status: protocol freeze proposal; no EXP number, no result, no decipherment claim.

## Purpose

Move from accumulating descriptive regularities to a falsifiable comparison of generative explanations. The immediate competition is:

- M1: pinned Greshko Naibbe, 78-card v2 and the separately declared 52-card variant; line-reset and continuous-state variants are distinct models.
- M2: ordinary message-preserving substitution/transposition or homophonic-cipher controls with a declared line-state policy.
- M3: Kummervold-style visual/combinatorial generator, treated as a competing model and not assumed true.
- M4: language controls (medieval Latin and Italian) with matched line/page structure.
- M5: non-linguistic shuffled and local-template generators.

No model may be tuned on the evaluation corpus. Every variant and parameter count must be declared before scoring.

## Stage 0 — integrity gates

1. Merge neither the Kummervold nor Naibbe audit merely because CI is green; require review of source pins, assumptions, and the experiment's scientific interpretation.
2. Pin the exact transcription, parser, tokenization policy, glyph map, table CSV, encoder source, and SHA-256 values in each run manifest.
3. Keep the 125 pages described as unopened in Kummervold's paper untouched. Do not infer their content or use them for tuning.
4. Distinguish the paper's 22-page blind aggregate from our own sealed holdout; neither is an independent replication merely by being called blind.
5. The current EVA edge-coupling audit is only a raw-character sensitivity check. It is not a reproduction of Kummervold's STA1 36-sign / 11-class analysis.

## Stage 1 — establish whether our inverse can recover planted plaintext

### Training/evaluation split

- Train character language priors on Caesar only.
- Use Virgil as the first held-out author/work, then reverse the direction with a separately frozen corpus split if corpus licensing and coverage permit.
- Never tune on the held-out test passages. Publish source hashes, eligible-line IDs, exclusion reasons, and seeds.
- Use multiple independent seeds and report per-passage distributions, not only pooled totals.

### Naibbe forward-channel variants

- Pin the upstream implementation and table hash.
- Score 78-card v2 and 52-card separately; never pool them.
- Score continuous state and line-local deck reset as separate hypotheses. The pinned upstream file driver resets per input line; a continuous-state variant must be labelled as a different model.
- Freeze normalization, J-to-I, K-to-C, W-to-UU, chunking, ciphertext respacing, and line-reset policy.
- The inverse must preserve every unigram and bigram decomposition, every split point, rejected-pair/deck consumption, and a no-parse state. Beam/retry limits are approximation parameters and must be swept in sensitivity analysis.

### Baselines

Compare identical ciphertexts and candidate lattices with:
1. uniform valid-path sampling (seeded; no lexicographic tie-break baseline);
2. deck-probability ranking;
3. a character language prior trained only on the training author/work;
4. an oracle upper bound, reported separately and never described as blind recovery.

### Metrics — keep channels separate

- plaintext letter normalized edit error;
- exact letter-sequence rate by line;
- emitted glyph-token boundary precision/recall/F1;
- ciphertext-space boundary F1;
- no-parse rate and candidate-lattice size;
- original plaintext word-boundary recovery is **not scoreable** for this channel because upstream removes original spaces before encryption. Any language-model word segmentation is inferred, not recovered.

### Noise conditions

Evaluate deletion-only, insertion-only, and combined ciphertext-space noise. The primary blind condition must not reveal the realized noise locations or rate. Include clean/no-noise diagnostic conditions, but do not use them as the sole headline.

**Gate 1:** if the inverse cannot recover planted held-out plaintext above the uniform baseline across independent passages and seeds, do not apply its rankings to Voynich as evidence of decipherment.

## Stage 2 — test the line-reset prediction fairly

Use the same held-out texts to compare:
- continuous-state Naibbe;
- line-reset Naibbe;
- message-preserving controls with continuous state;
- line-local message controls;
- Kummervold-style non-message generator;
- natural-language controls;
- line-template-preserving shuffled controls.

Measure within-line and paragraph-internal line-break dependence with the same statistic and boundary eligibility across all arms. Charge line-reset models for extra reset parameters. Do not add a reset after seeing a Voynich-only failure.

The current raw-EVA character MI audit is a sensitivity check only. A true reproduction of the published result requires the exact STA1 whole-stroke transcription, 36-sign segmentation, 11-class mapping, page split, and published null procedure. EVA character results must not be relabelled as STA1 results.

## Stage 3 — Kummervold replication gates

1. Obtain the author's exact reproduction archive and verify its stated SHA-256 before extraction.
2. Verify source identities, licences, locus ledger, and 79/22/125 split manifests.
3. Reproduce the open-set metrics unchanged before making any adaptation.
4. Reproduce the 22-page blind aggregate only as a check of the paper's reported evaluation, not as our independent holdout.
5. Keep the 125 unopened pages sealed. Any future independent test must use a separate evaluator and a timestamped prediction manifest.
6. Only after text-only replication, consider image/layout replication; it requires exact word-box coordinates, scans, and blinded annotation. Plain EVA text cannot test margin-overwrite claims.

## Stage 4 — model selection and decision rules

- Predeclare a common scorecard and complexity penalty before looking at Voynich evaluation scores.
- Correct for multiple comparisons across signs, positions, sections, and boundary types.
- Use folio/quire-grouped splits; never random-split lines from the same folio across train and test.
- Report negative, null, and failed runs. Preserve prior outputs; corrections create new versioned outputs.
- A model is not a decipherment unless it produces a stable, independently checkable reading of previously unseen manuscript material, with a reproducible mapping and predictions that survive blinded evaluation.

## Immediate next actions

1. Complete independent review of PR 331's line-reset decoder correction and run the pinned encoder/decoder round-trip tests.
2. Complete independent review of PR 330's Kummervold literature audit.
3. Run the existing `eva-line-reset-edge-coupling` workflow on the corrected parser/corpus state; label it raw-EVA sensitivity only.
4. Build the full candidate-lattice inverse benchmark on held-out Latin before any further Voynich application.
5. Do not create a new EXP number until executable code, frozen manifest, tests, and an actual result artifact exist.

## Stop conditions

Stop or redesign a model if it fails planted-plaintext recovery, depends on post-hoc line resets, changes source normalization after evaluation, or only performs well on manuscript-fitted glyph tables. No score or CI status alone authorizes a translation claim.
