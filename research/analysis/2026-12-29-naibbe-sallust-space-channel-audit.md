# 2026-12-29 Naibbe Sallust independent-author space-channel audit

Status: AUDIT OF AN EXISTING SYNTHETIC PILOT / NOT A NEW EXPERIMENT / NOT A VOYNICH DECIPHERMENT.

## Run and provenance

- GitHub Actions: [run 52417556425](https://github.com/kyrian20/voynich-autoexploration/actions/runs/52417556425), workflow `.github/workflows/naibbe-sallust-full-inverse-noise.yml`, run #4, conclusion `success`.
- Run commit: `e01bbcdae26f24a6321b8ed88d905f13a648e890` (unsigned; GitHub reports `verified=false`).
- Artifact: `naibbe-sallust-full-inverse-noise`, artifact ID `18100913889`; `result.json` and `rerun.json` are byte-identical.
- Latest repository run checked before this audit: [run 52552734106](https://github.com/kyrian20/voynich-autoexploration/actions/runs/52552734106), success, commit `6d0a38f9ff07464df1c509f0198b28c2a0642504`.
- Naibbe upstream implementation pinned to `5145f526b52741a6dca14201147f687e62c7162e`; contextual reference commit `aaf31b50f549b7f987a9c20e24f420c4656b7432`.
- Forward variant: 78-card; weights alpha 28, beta1 14, beta2 11, beta3 11, gamma1 7, gamma2 7.
- Training: Julius Caesar, *De bello Gallico*, 500 lines, 29,271 letters, 4,981 words.
- Held-out author/work: Sallust, *Bellum Catilinae*, 10 sections, 1,242 letters, 224 words.
- Seeds: 19, 2706, 20261226. They reuse the same ten Sallust sections; they are not independent test passages.

## Verified SHA-256 values

```text
research/naibbe-blind-inverse-sallust-noise.py  c944d995f5f783d5ac7651d572c3c01e582a81e5db332cf85985d5991964b61f
tests/test_naibbe_space_channel.py              e00b4d35723c390cc9b5f4c2eaec09f814685063f71ec654471b8747cfd5d462
research/vendor/naibbe-v2-5145f526.py           8a28fc7677a9a117ad79e8060b42059eb17069bea58d82ccf7ef1f0747ea06b7
research/vendor/naibbe-tables-5145f526.csv      4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec
Caesar training corpus                            026e9c30e84e2418936db5784c1857c30780066df0ae724c959846aac75b1e33
Sallust held-out corpus                            b845988e9a928195faea10c7933c68ac67cdc58719af7593da4bf8db9b740ff1
output/result.json                                a513be65d8cee6003707666f3dcd5f9f2b8891bb324b67ed11c3d0e7253dde71
```

## Results

Each cell below gives letter error rate (LER) / exact lines out of 30 / word-boundary F1 / word error rate (WER). Results are pooled over the three seeds; 30 line-seed evaluations reuse the same ten sections.

| Deleted / inserted ciphertext spaces | Uniform | Cryptographic | Caesar-trained language |
|---|---|---|---|
| 0% / 0% | 0.000 / 30 / 0.737 / 0.585 | 0.000 / 30 / 0.737 / 0.585 | 0.000 / 30 / 0.737 / 0.585 |
| 0% / 10% | 0.193 / 0 / 0.167 / 0.711 | 0.050 / 4 / 0.315 / 0.640 | 0.005 / 24 / 0.675 / 0.591 |
| 0% / 25% | 0.411 / 0 / 0.164 / 0.796 | 0.069 / 2 / 0.269 / 0.650 | 0.006 / 22 / 0.668 / 0.592 |
| 10% / 0% | 0.184 / 0 / 0.228 / 0.698 | 0.003 / 25 / 0.689 / 0.586 | 0.003 / 24 / 0.705 / 0.595 |
| 25% / 0% | 0.413 / 0 / 0.171 / 0.810 | 0.013 / 16 / 0.643 / 0.592 | 0.009 / 20 / 0.679 / 0.598 |
| 25% / 25% | 0.761 / 0 / 0.129 / 0.914 | 0.073 / 1 / 0.299 / 0.658 | 0.016 / 14 / 0.639 / 0.609 |

The word-span F1 of the language model is only 0.441 under 25% deletion plus 25% insertion (crypto 0.180; uniform 0.030).

## Interpretation

1. This is a useful cross-author synthetic positive control: the language model and segmenter are trained on Caesar and never on Sallust or Cicero; the held-out plaintext is Sallust.
2. On this small pilot, language weighting recovers letters much better than uniform ranking under inserted-space noise. Cryptographic weighting is competitive on deletion-only noise. Uniform ranking performs poorly once boundaries are corrupted.
3. **Word recovery remains weak even with perfect letters and no ciphertext-space noise:** all three decoders recover all 30 letter lines exactly, but word-boundary F1 is 0.737 and WER is 0.585. This isolates plaintext word segmentation as a major unresolved bottleneck because Naibbe removes plaintext spaces before encryption.
4. Noise rates are supplied to the inverse; they are not estimated blindly. The inverse marginalizes card weights and does not infer evolving deck order/state. It excludes upstream-rejected ambiguous bigram decompositions.
5. The 52-card variant was not tested. Three seeds reuse the same ten passages, so they do not increase the number of independent test texts.
6. No Voynich folio was evaluated. No plaintext phrase was recovered from the manuscript. These results validate only parts of a synthetic Naibbe inversion pipeline.
7. The workflow and artifact hashes establish byte-level provenance. An explicit licence statement for this exact committed Sallust derivative was not found in the inspected workflow; retain that as an open provenance/licence check before redistributing the corpus.

## Decision and next falsifiable step

- Do not register this as a new EXP; it audits and interprets an existing run.
- Keep the Caesar-to-Sallust split frozen. Do not tune the segmenter on Sallust.
- Next: a separate Italian pilot with one author/work for training and a different author/work for held-out testing, after documenting exact corpus source, version and licence. Keep uniform, cryptographic and language ranking; report letters, glyph boundaries, word boundaries, exact word spans and WER separately.
- Before any VMS application, require the same pipeline to beat a fair baseline on independent known plaintext and retain negative controls. Never infer a translation from candidate rankings.
