# Naibbe blind inverse pilot — corrected uniform baseline (2026-12-24)

## Execution provenance

- Workflow run: https://github.com/kyrian20/voynich-autoexploration/actions/runs/51509282095
- Run conclusion: success; job `pilot` completed all steps, including uniform-path tests, two identical pilot executions, and artifact upload.
- Commit: `87ddf6f31cb57edf3ce08a31d1b04530c71d8e7c`
- Artifact: `naibbe-blind-inverse-pilot-51509282095`
- Artifact ID: `17736797020`
- Artifact ZIP SHA-256: `8ba54868da629591d3c88a54f99eb76a1e64518efa5d82fd773f30fef8d5e1ba`
- `result.json` and `rerun.json` are byte-identical.
- Naibbe upstream commit: `5145f526b52741a6dca14201147f687e62c7162e`

## Corpus and source hashes

- Caesar, *De Bello Gallico* (training, 500 eligible lines): `026e9c30e84e2418936db5784c1857c30780066df0ae724c959846aac75b1e33`
- Virgil, *Aeneid* (test, 60 eligible lines): `c844c7d1c6fa4cf798e8bd8b13a855054820811add902e63db7edea5a4f3aa37`
- Vendored Naibbe implementation: `8a28fc7677a9a117ad79e8060b42059eb17069bea58d82ccf7ef1f0747ea06b7`
- Naibbe table: `4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec`
- Pilot script: `8dd26062a934cd5ff6ae3656bca10977aac73304d53a0e8f461ab1323dac18aa`

## Results

180 decodes per method (60 held-out Virgil lines × 3 seeds: 19, 2706, 20261223).

| Decoder | Exact lines | Exact-line rate | Letter edit error |
|---|---:|---:|---:|
| Uniform complete-path sampler | 0/180 | 0.00% | 75.49% |
| Cryptographic deck-probability ranking | 119/180 | 66.11% | 2.02% |
| Caesar-trained character trigram ranking | 90/180 | 50.00% | 3.71% |

Per-seed exact-line counts (crypto / language / uniform): 40/30/0; 38/26/0; 41/34/0. The repeated execution reproduced the same JSON exactly.

## Interpretation and limitations

The corrected uniform decoder samples complete valid segmentations with equal path probability using downstream completion counts. Its 0/180 exact-line result and 75.49% letter edit error are therefore a meaningful baseline for this pilot, unlike the former lexicographic tie-break baseline. The crypto ranking outperformed the Caesar-trained trigram ranking on these data.

This is a controlled inversion test of synthetic Naibbe ciphertext, not evidence that the Voynich is Naibbe or that Voynich text has been recovered. Seeds reuse the same 60 Virgil lines and are not independent corpora. The upstream method removes original plaintext word spaces; the pilot does not score original word boundaries. It applies 3% ciphertext-space deletion only, with no inserted-space condition. Only uniquely invertible emitted token types are decoded. The language model is trained on Caesar, while the test author is Virgil.

No new EXP identifier is assigned here: the experiment register contains unresolved historical ID collisions and explicitly requires reconciliation before assigning new IDs. This report does not modify frozen EXP records.

## Next falsifiable step

Freeze the decoder and evaluate a new Latin author/work not used in training or this pilot. Separately test (a) no space corruption, (b) deletion, (c) insertion, and (d) combined insertion/deletion. Report character recovery, glyph-boundary recovery, word-boundary recovery, exact words, and exact lines separately. Add an Italian train/test pair only after corpus provenance, version, and license are recorded. Do not tune on Cicero or on reserved Voynich folios.
