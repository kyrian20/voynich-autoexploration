# Audit of the 2026-12-16 Latin inverse control

Date: 2026-12-23

## Scope

This is a code/result audit, not a new EXP and not an end-to-end Naibbe experiment. It does not modify frozen EXP files or the Ciceronian checkpoint.

## Source inspected

- Script: `research/2026-12-16-naibbe-literal-latin/run.js`
- Script blob SHA: `f3c97a23e42b66b0e5a500abc7b0e1b70b3da390`
- Result JSON blob SHA: `0ba6d40ab5c89819af2c6b185e4274f27f9d4859`
- Workflow: `.github/workflows/naibbe-latin.yml`
- Pinned source table blob: `5cd34fb81d80faf3b4d57dbf1719c05ffde25302`
- Training source: Perseus canonical-latinLit Aeneid blob `6f47ddf62b02aeb268f3dd6fca1eb3761e7ca407`
- Test source: Perseus canonical-latinLit Caesar blob `8313007609bcfe2e37ddc1296ff958fc8e1f779f`

## What the script actually tests

Training uses 1,500 clean Aeneid rows (9,419 words; 55,634 characters). Evaluation uses 200 clean Caesar paragraph rows (5,432 words; 32,106 characters; 3,012 test words absent from the training vocabulary).

The script builds a unigram/bigram substitution option map from the Naibbe table CSV. It then creates test blocks with `truth.match(/.{1,2}/g)`: deterministic alternating 1–2 character chunks, not the pinned Naibbe random-dice respacing procedure. For each block it samples a glyph from the option map, then applies three inverse-choice policies:
- uniform random among inverse candidates;
- maximum table-derived weight;
- a Viterbi-like character bigram score trained on Aeneid.

The true block segmentation is retained in the evaluation loop. The inverse decoder is given each emitted glyph token as a token; it is not asked to recover boundaries after deleting ciphertext spaces. It also does not recover an unknown card sequence. The output plaintext is segmented into words using the Aeneid-trained lexicon/character model, and compared with Caesar's original word spans.

Therefore this is a useful table-level ambiguity/noise control, but **not a full Naibbe encoder/inverse**. The result must not be described as proof that the original Naibbe cipher has been inverted.

## Recovered results

Across three seeds (19, 2706, 20261216), each over the same 200 Caesar paragraphs:

| Decoder | Character accuracy range | Ambiguous-block accuracy range | Word-span F1 range | Exact original word-spacing rows |
|---|---:|---:|---:|---:|
| Uniform | 99.20–99.30% | 46.67–49.10% | 0.3905–0.3937 | 0/200 each seed |
| Table-weighted | 99.48–99.51% | 63.51–67.21% | 0.3923–0.3942 | 0/200 each seed |
| Aeneid character-bigram | 99.92–99.94% | 94.14–95.83% | 0.3991–0.4003 | 0/200 each seed |

The apparent high character accuracy is dominated by uniquely invertible emitted options. The ambiguous-block metric is more discriminating. The language model improves character selection substantially, but word recovery remains weak: F1 is about 0.40 and exact word segmentation is 0/200. These are three seeds over the same held-out work, not three independent authors or independent test corpora.

## Reproducibility caveats

The workflow `.github/workflows/naibbe-latin.yml` verifies source blob hashes, executes the script twice, and compares outputs. This verifies deterministic reproduction of the existing control, not the validity of the cipher model. Its random-blocks companion replaces deterministic chunking with random 1/2-character blocks, but still does not implement the original dice respacing or blind ciphertext-boundary recovery.

The script normalizes and filters source rows; inline editorial-tag rows are excluded. Corpus licensing/version metadata should be retained with the source blob identifiers before making broader claims.

## Next falsifiable task

Implement a separately tested forward path using the pinned Naibbe v2 source, including its actual dice-based respacing and card-selection procedure. Then implement a blind inverse that receives only ciphertext, does not receive plaintext chunk boundaries or the sampled card sequence, and is evaluated at three separate levels:
1. character recovery;
2. glyph-token boundary recovery after independently applied ciphertext-space insertion/deletion;
3. original plaintext word-boundary recovery, explicitly treated as a separate inference problem because Naibbe removes original spaces.

Freeze all parameters using Aeneid training only. Use Caesar as a first held-out Latin control only after the actual forward path is verified, then use a different held-out author/work for a second test. Do not tune on Cicero or on Voynich folios. Preserve F04 line barriers and continuity constraints for any later manuscript comparison.

## Self-audit

- **Target-awareness:** The inverse candidate table is derived from the pinned Naibbe substitution catalogue; the language model is trained on Aeneid. No Voynich target statistic is used in this control.
- **Feature-destroying implementation:** The script does not implement the original random respacing; it uses deterministic 1–2 character chunks. It also preserves emitted token boundaries.
- **Extrapolation:** Results apply only to this table-level synthetic control and these three seeds over one Caesar test selection.
- **Negative-result scope:** Word segmentation is weak in this control (F1 approximately 0.40; exact spaced rows 0/200). This does not rule out a fuller inverse or another language model.
- **Control behavior:** Oracle character/block recovery is 100% by construction. The inverse decoders fall below oracle; language bigram weighting improves ambiguous-block selection but barely improves word segmentation. No claim about Voynich meaning or translation is supported.

No EXP identifier is assigned: this is an audit of existing code and outputs, not a new experiment.
