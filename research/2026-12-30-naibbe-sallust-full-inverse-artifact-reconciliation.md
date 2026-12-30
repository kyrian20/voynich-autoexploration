# Naibbe Sallust full-inverse artifact reconciliation — 2026-12-30

**Status:** artifact recovered and independently inspected in this review; audit only, not a new experiment, not an EXP, and not a Voynich-folio test.

## Execution and provenance

- Workflow: `.github/workflows/naibbe-sallust-full-inverse-noise.yml`
- Run: https://github.com/kyrian20/voynich-autoexploration/actions/runs/52417556425 — run 4, completed/success (2026-12-29).
- Executed commit: `e01bbcdae26f24a6321b8ed88d905f13a648e890`.
- Job: `pilot`, all substantive steps succeeded, including unit tests, two identical computations, and artifact upload.
- Artifact ID: `18100913889`; archive SHA-256: `eab523e72d2d2becfb61fcfdf378e131b298c517c445acf6a7a6ce9128b5f996`.
- Result JSON SHA-256: `a513be65d8cee6003707666f3dcd5f9f2b8891bb324b67ed11c3d0e7253dde71`.
- Runner SHA-256: `c944d995f5f783d5ac7651d572c3c01e582a81e5db332cf85985d5991964b61f`.
- Test SHA-256: `e00b4d35723c390cc9b5f4c2eaec09f814685063f71ec654471b8747cfd5d462`.
- Naibbe v2 source SHA-256: `8a28fc7677a9a117ad79e8060b42059eb17069bea58d82ccf7ef1f0747ea06b7`.
- Naibbe table SHA-256: `4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec`.
- Caesar training SHA-256: `026e9c30e84e2418936db5784c1857c30780066df0ae724c959846aac75b1e33`.
- Sallust test SHA-256: `b845988e9a928195faea10c7933c68ac67cdc58719af7593da4bf8db9b740ff1`.

## Frozen protocol

- Forward encoder: Greshko Naibbe v2, pinned commit `5145f526b52741a6dca14201147f687e62c7162e`; contextual reference `aaf31b50f549b7f987a9c20e24f420c4656b7432`.
- 78-card weights: alpha 28, beta1 14, beta2 11, beta3 11, gamma1 7, gamma2 7.
- Training: first 500 eligible Caesar lines; held-out test: ten Sallust sections.
- Seeds 19, 2706, 20261226 reuse those same ten sections; 30 line-runs are not 30 independent texts.
- Decoders: seeded uniform path sampling, crypto/card-probability Viterbi, and Caesar-trained trigram-language Viterbi.
- Space deletion/insertion rates are supplied to the decoder; no blind rate estimation.
- The forward encryption is the pinned 78-card v2 encoder. The inverse uses marginal no-replacement card-pair probabilities, **not** a posterior over the evolving deck order/state; it also excludes decompositions disallowed by upstream UNAMBIGUOUS mode.

## Recovered results

Metrics below are aggregated over 30 line-runs per condition. Exact letters are out of 30. LER = letter edit error rate; WER = word error rate.

| Cipher-space deletion / insertion | Decoder | Exact letter lines | LER | Glyph-boundary F1 | Word-boundary F1 | Word-span F1 | WER |
|---|---|---:|---:|---:|---:|---:|---:|
| 0 / 0 | Uniform | 30/30 | 0.0000 | 1.000 | 0.737 | 0.521 | 0.585 |
| 0 / 0 | Crypto | 30/30 | 0.0000 | 1.000 | 0.737 | 0.521 | 0.585 |
| 0 / 0 | Language | 30/30 | 0.0000 | 1.000 | 0.737 | 0.521 | 0.585 |
| 0 / 0.10 | Uniform | 0/30 | 0.1932 | 0.938 | 0.167 | 0.072 | 0.711 |
| 0 / 0.10 | Crypto | 4/30 | 0.0502 | 0.980 | 0.315 | 0.190 | 0.640 |
| 0 / 0.10 | Language | 24/30 | 0.0051 | 0.997 | 0.675 | 0.475 | 0.591 |
| 0.10 / 0 | Uniform | 0/30 | 0.1844 | 0.938 | 0.228 | 0.090 | 0.698 |
| 0.10 / 0 | Crypto | 25/30 | 0.0030 | 0.998 | 0.689 | 0.487 | 0.586 |
| 0.10 / 0 | Language | 24/30 | 0.0030 | 0.999 | 0.705 | 0.497 | 0.595 |
| 0.25 / 0.25 | Uniform | 0/30 | 0.7609 | 0.729 | 0.129 | 0.030 | 0.914 |
| 0.25 / 0.25 | Crypto | 1/30 | 0.0733 | 0.964 | 0.299 | 0.180 | 0.658 |
| 0.25 / 0.25 | Language | 14/30 | 0.0158 | 0.992 | 0.639 | 0.441 | 0.609 |

The artifact also contains the 25%-deletion-only and 25%-insertion-only cells; all conditions are preserved in the original JSON.

## Interpretation and limitations

1. At zero ciphertext-space noise, all three methods recover the letters exactly in these 30 runs. This is a useful positive control for the selected channel, not evidence that the cipher explains the manuscript.
2. With 10% insertion, the language prior recovers 24/30 exact letter lines, compared with 4/30 for crypto weighting and 0/30 for uniform sampling. With 25% deletion plus 25% insertion, the counts are 14/30, 1/30 and 0/30 respectively.
3. Word recovery remains weak even when letters are exact: at zero noise, WER is 58.5%, word-boundary F1 0.737 and word-span F1 0.521. No exact word sequence is reported. This demonstrates that character recovery and lexical segmentation are separate problems.
4. The decoder is told the true insertion/deletion rates; this is not a blind channel-estimation result.
5. The inverse marginalizes card probabilities and does not infer evolving deck order/state. Therefore this is a full pinned v2 forward simulation with a restricted inverse, not a complete joint-state Naibbe inversion.
6. No Voynich folio, image, or reserved text was evaluated. This result cannot be counted as evidence for a Voynich plaintext or decipherment.

## Next falsifiable action

Do not repeat the fixed 10-section Sallust run. The next step is a preregistered independent-author benchmark with the exact v2 forward path and an inverse that explicitly models or marginalizes the evolving deck state, while keeping uniform, crypto-weighted and language-prior candidates identical. Estimate unknown space-noise rates in a separate blind condition. Train on one Latin author and test on a genuinely different author/work; report letter, glyph-boundary and word metrics separately. Only after the blind synthetic controls succeed should any reserved folio be considered.
