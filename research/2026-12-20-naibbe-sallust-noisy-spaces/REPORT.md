# Naibbe — transfer to Sallust and noisy space control (2026-12-20)

## Status
Completed experiment; local JavaScript execution repeated with identical JSON, then GitHub Actions reproduced it twice from verified Git blobs. No Voynich folios evaluated; no decipherment claim. Frozen historical experiments not modified.

- Code frozen before evaluation: `1ab198bf50884e633513ee9116b63b47e6f10891`.
- Archived results: `d9fa86db333d0c14526a93cc2497f21d71e3a966`.
- Reproduction workflow: `770c48808c8953dc46ba38180ff3cc2d3a0dd174`.
- Successful run: https://github.com/kyrian20/voynich-autoexploration/actions/runs/50651662863
- Artifact: 17375564842; SHA-256 `9b3477402d6a3b1ec4070042b4d8e555f5f8971cfa50b0a60349defde5054f9c`.

## Inputs and protocol
Naibbe table at https://github.com/greshko/naibbe-cipher/tree/5145f526b52741a6dca14201147f687e62c7162e (MIT, copyright 2025 greshko), blob `5cd34fb81d80faf3b4d57dbf1719c05ffde25302`. The independent Latin control derives from the frozen Virgilio–César experiment 8712063, not the unarchived César–Cicerón trigram checkpoint. The original bigram character model and word segmenter are unchanged.

Training: first 1500 eligible lines of Virgil's *Aeneid*, Greenough 1881 (PerseusDL, blob `6f47ddf62b02aeb268f3dd6fca1eb3761e7ca407`); 55,634 letters, 9,419 words. Test: first 30 eligible sections of Sallust's *Catilina*, Ahlberg 1919 (blob `24f549cff472edfc16ec452aa49766de53429f3c`); 3,695 letters and 646 words. Corpus snapshot https://github.com/PerseusDL/canonical-latinLit/tree/ec4cd4eacc2fb15239e769bb45e8cc4770ee2412, CC BY-SA 4.0 unless otherwise indicated by Perseus. No full corpora redistributed; the runner includes source retrieval and verifies blob hashes. Repeated encipherments with seeds 19, 2706, 20261216. The known segment rule is two plaintext letters per block, except possibly the final singleton. Each interglyph gap is independently flipped at rate r (0, 0.1, 0.25, 0.5). Decoder knows r and the pairing rule. Dynamic programming maximizes table weight and optionally frozen character transitions, with a noisy-space channel likelihood.

## Main results

| Condition | Exact letters (out of 90) | Letter edit error | Cipher boundary F1 | Plain word boundary F1 | Exact word spans F1 | All words exactly recovered |
|---|---:|---:|---:|---:|---:|---:|
| Known boundaries, uniform | 54 | 0.884% | 1.000 | .690 | .470 | 0 |
| Known, table weighted | 60 | 0.631% | 1.000 | .693 | .473 | 0 |
| Known, linguistic + table | 82 | 0.144% | 1.000 | .697 | .479 | 0 |
| 10% flips, linguistic + table | 68 | 0.478% | .996 | .692 | .472 | 0 |
| 25% flips, linguistic + table | 46 | 1.209% | .988 | .666 | .446 | 0 |
| 50% flips, linguistic + table | 40 | 1.461% | .985 | .662 | .447 | 0 |
| Oracle letters (no cipher recovery needed) | 90 | 0% | 1.000 | .701 | .484 | 0 |

At 25% the perturbation removed 1,420 true boundaries and inserted 6,548 false ones over the 90 repetitions. At 50% the marks are uninformative conditional on gap position. In the 102 ambiguous blocks at known boundaries, 53/102 uniform, 67/102 weighted, 94/102 combined. All counts and additional weighted-only noise results reside in result.json. The 90 repetitions reuse 30 different sections, so are not independent samples.

**Negative finding:** the old segmenter recovers no entire section with exact word spacing, even when given perfect letters. This isolates lexical segmentation as a critical failure under these conditions; high character accuracy on synthetic ciphertext is not evidence that the actual manuscript is Latin or uses Naibbe.

**Next falsifiable recovery experiment:** freeze a word-aware joint decoder or a separate stronger word segmentation model trained only on a distinct prose author (e.g. Caesar), evaluate on a *new* Latin author outside this test set, report oracle word segmentation and joint decoding separately, and do not tune on Sallust or Cicero. Only after natural-language recovery succeeds on controls should unknown Voynich text be considered. Do not equate this simplified independent-block channel with the complete Naibbe cipher.
