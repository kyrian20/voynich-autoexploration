# Joint word-aware Naibbe transfer to Livy — 2026-12-20

## Status
Completed literal-recovery control; local JavaScript result independently reproduced twice in successful GitHub Actions run 50652791633. No Voynich folios or actual historical plaintext recovered. No frozen EXP changed.

Code frozen before evaluation: `36e132a50204005901cf02a134f45355de86abb1`; archived result: `9781b94ef00e5bbf86c77dfc27509092ee2b7b4b`; workflow: `b89d545c7c1bf0bee0573baaa1a3da72fc9738b5`. Run: https://github.com/kyrian20/voynich-autoexploration/actions/runs/50652791633 . Artifact ID 17376108421; SHA-256 `26f13398f8eced8e9b927e65038e41bfca513a3b46209152883894bae1714c99`.

## Protocol
Compare (A) previous two-stage letter bigram + lexicon unigram segmentation, (B) same decoded letters + exact spaced character 4-gram segmentation, and (C) joint, space-aware 4-gram decoding using 64-state beam per ciphertext offset. The language model includes spaces/EOS, hierarchical count-based interpolation with prior mass 5, and allows inserting a plaintext space between the two letters of a cipher block. Both two-stage variants share exactly the same letter predictions. Oracle runs compare word segmentation given actual letters. Tables and character normalization reused from the prior experiment. Ciphertext is synthetic, fixed plaintext pair length 2 except final singleton; known symmetric interglyph space flip probabilities 0, .25, .5. Seeds fixed at 19, 2706, 20261216. Same enciphered texts across methods, no tuning on Livy, Sallust or Cicero.

- Naibbe table: MIT, copyright 2025 greshko; https://github.com/greshko/naibbe-cipher/tree/5145f526b52741a6dca14201147f687e62c7162e ; blob `5cd34fb81d80faf3b4d57dbf1719c05ffde25302`.
- PerseusDL/canonical-latinLit at `ec4cd4eacc2fb15239e769bb45e8cc4770ee2412`, CC BY-SA 4.0 unless otherwise indicated. Training Caesar *De bello Gallico*, Holmes 1914, blob `8313007609bcfe2e37ddc1296ff958fc8e1f779f` (first 2000 lines; 535 eligible paragraphs, 81,838 letters, 13,669 words). Test Livy *Ab urbe condita*, Weissenborn & Mueller 1884–1911, blob `318131209af76744e1dcd2a54a714d42b7177978` (first 1500 lines; first 30 eligible paragraphs in Book I with 10–80 words, 5,328 letters, 930 words, 444 out of training vocabulary). Source hashes verified in Actions. 
- 90 cipher repetitions reuse 30 unique test passages. Word oracle evaluated once per passage.

## Results: exact letters and word edit error
| Noise rate | Method | Exact letters /90 | Letter edit error | Word edit error | Word span F1 | Glyph boundary F1 |
|---|---|---:|---:|---:|---:|---:|
| 0 | A | 80 | .125% | 58.92% | .516 | 1.000 |
| 0 | B | 80 | .125% | 43.73% | .656 | 1.000 |
| 0 | C | 84 | .075% | 43.69% | .658 | 1.000 |
| .25 | A | 36 | 1.045% | 60.90% | .496 | .990 |
| .25 | B | 36 | 1.045% | 45.99% | .635 | .990 |
| .25 | C | 51 | .657% | 44.19% | .630 | .995 |
| .50 | A | 29 | 1.358% | 61.11% | .491 | .985 |
| .50 | B | 29 | 1.358% | 46.99% | .625 | .985 |
| .50 | C | 46 | .845% | 44.59% | .605 | .993 |

Oracle word edit error: lexicon 58.71%, spaced LM 43.44%. Oracle word boundary F1: .727 versus .842; exact word span F1 .517 versus .660. At 25% noise, joint increases full-letter recovery from 36 to 51/90 and decreases word edit error relative to both baselines; word span F1 and word boundary F1 are slightly worse than two-stage spaced LM. At 50% the same trade-off holds. Do not select method by a single metric. Exact fully spaced passages: zero for all methods, including both oracles.

## Consequences
The character space model improves segmentation of Latin prose even when letters are perfect, but word recovery is inadequate. The joint model reduces letter edits more consistently under corrupted cipher boundaries than the frozen two-stage model, with the noted word-span tradeoff. These results validate an algorithmic improvement on synthetic data, not a historical cipher identification. The known pair rule, known space-noise rate, beam approximation, limited training corpus and 30-passage test constrain generalization. 

Next falsifiable step: improve the *oracle* segmentation bottleneck using a larger fixed Latin prose training corpus and a word-level morphological/character spelling model, before expanding the joint search. Use a distinct held-out author, keep the current Livy and Sallust controls frozen, and preregister a minimum improvement in oracle word error and exact phrase recovery. Do not mistake repeated tests or higher character accuracy on synthetic Naibbe for Voynich translation.
