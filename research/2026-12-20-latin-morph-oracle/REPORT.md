# Latin morphology proxy: oracle segmentation, Tacitus held-out — 2026-12-20

## Status
Completed oracle literal-recovery control. Local results reproduced twice in successful GitHub Actions run 50653382148. No ciphertext or Voynich folios evaluated. Frozen EXP files untouched.

Code frozen before evaluation: `03dd3b6643956c30d54233191db923ae7f829026`; archived results: `dd3b3df33a1455b8b09899e0ef2fd3d9a6e6c6fb`; workflow: `f976a7e786b7202abb1af0fda5a79ac8cf6b3a2a`.
Run https://github.com/kyrian20/voynich-autoexploration/actions/runs/50653382148 ; artifact 17376903289 SHA-256 `e43777e0598689dd089e7681d08c26da6207b97b55632fdbc6b7a76ab1f67ae8`.

## Protocol
Compare original lexicon unigram, spaced character 4-gram (previous Livy control), word-level open-vocabulary spelling model, and a statistical stem/ending mixture. All train on identical data. Learned from word types: candidate suffixes length 1–4, stem at least 3, uniformly weighted splits. Stem and suffix distributions factorized; open stem spelling fallback .2; word spelling/morphology mixture .5; open-word mass .2. Exact word-level Viterbi with length cap 20 and optional word bigram backoff 5 or 20 (or unigram). Select only context strength on disjoint Caesar development set; matched spelling model has same context strength. The selected model is unigram (k=0), so word bigram context is not supported by this development comparison. No tuning on Tacitus, Sallust, Livy or Cicero.

Pre-evaluation gate (in frozen code): >=.05 absolute WER reduction versus spaced character model AND >=.05 three-word span F1 improvement. Exact complete passages reported separately.

Data: PerseusDL/canonical-latinLit at `ec4cd4eacc2fb15239e769bb45e8cc4770ee2412`, CC BY-SA 4.0 explicitly stated in both TEI headers. Caesar *De bello Gallico*, Holmes 1914, blob `8313007609bcfe2e37ddc1296ff958fc8e1f779f`; first 6000 source lines, first 1600 eligible paragraphs training (37,918 words, 231,431 letters, 8,917 types), next 60 eligible paragraphs of 10–80 words development (1,406 words). Tacitus *Agricola*, Furneaux 1899–1900, blob `2c1cd209eee8bfec93ea621927c2f80197b702ff`, first 30 eligible paragraphs of 10–80 words (944 words, 5,886 letters, 423 OOV). Exact Git blobs verified by workflow. No full source corpora redistributed; script uses verified external input. 

## Held-out results
| Model | Word edit error | Word boundary F1 | Word-span F1 | 3-word span F1 | Fully correct passages /30 |
|---|---:|---:|---:|---:|---:|
| Original lexicon | 54.45% | .767 | .553 | .274 | 0 |
| Spaced character 4-gram | 34.53% | .884 | .729 | .490 | 1 |
| Matched spelling unigram | 37.08% | .869 | .698 | .446 | 0 |
| Stem/ending + spelling unigram | 26.17% | .908 | .788 | .590 | 0 |

**Gate passes:** 8.37 percentage points lower WER and +.0996 3-word span F1 versus spaced 4-gram. Matched spelling ablation is also worse than morphology, so the improvement is not simply adding an open-vocabulary spelling distribution. Dev WER morphology unigram 7.61%, bigram k=20 8.11%, bigram k=5 9.25%; all development and test metrics, counts, examples and negative outcomes are in result.json. The contextual model was not selected. Morphology still recovers zero fully correct held-out passages while spaced baseline recovers one; no claim of complete phrase decoding. A three-word span F1 is not a percentage of complete passages.

## Limits and next step
This model learns statistical stem/ending candidates, not validated Latin lemmata or grammatical categories. It is an oracle spacing control with perfect letters; no inference about Naibbe or manuscript language. Word length cap can exclude reference words. Only 30 held-out natural passages; no independent replication across authors yet. Do not equate oracle progress with Voynich translation.

Next: freeze the selected morphology unigram and integrate it into a joint cipher lattice/beam or n-best reranker. Use a fresh Latin author not used for training or any prior held-out evaluation. Include the same-corpus spaced 4-gram joint baseline, two-stage morphology, joint morphology, oracle segmentation and exact letter/word/three-word span metrics at 0, .25, .5 symmetric cipher-space flips. Verify exact source hashes and reproduce in CI. Keep all current controls frozen.
