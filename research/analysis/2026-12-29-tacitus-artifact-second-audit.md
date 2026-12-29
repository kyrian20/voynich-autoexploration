# Second audit: Naibbe–Tacitus independent-space-noise artifact

**Date:** 2026-12-29  
**Run:** [52501794767](https://github.com/kyrian20/voynich-autoexploration/actions/runs/52501794767)  
**Run commit:** `edeb2baaa39b7fdf56d56a692afa6ff8079bdc46`  
**Artifact:** `naibbe-tacitus-independent-space-noise`  
**GitHub artifact digest:** `sha256:cb0ca02fd17063443b607e52e54155cb7d4a984d1f46bb2fe642e38861d3a8eb`  
**Downloaded ZIP SHA-256:** `cb0ca02fd17063443b607e52e54155cb7d4a984d1f46bb2fe642e38861d3a8eb`

## Reproduction and source receipts

The archive contains `result.json`, `rerun.json`, and `hashes.txt`. The two JSON files are byte-identical in the workflow; the downloaded archive digest matches the GitHub artifact digest.

- Runner: `research/2026-12-24-naibbe-tacitus-independent-space-noise/run.js`
- Runner SHA-256: `6dafd31f65d4f92c6b96c3ae1e9b1f1cf9f9029917a463fab48e28fb2abe77c5`
- Result JSON SHA-256: `b51446c7827119e212dbcfe696f08e18605ce8b011916c785c2808579c3901ae`
- Naibbe tables blob: `5cd34fb81d80faf3b4d57dbf1719c05ffde25302` (requested pinned source `5145f526b52741a6dca14201147f687e62c7162e`)
- Aeneid TEI blob: `6f47ddf62b02aeb268f3dd6fca1eb3761e7ca407`
- Tacitus TEI blob: `2c1cd209eee8bfec93ea621927c2f80197b702ff`
- Context reference: `aaf31b50f549b7f987a9c20e24f420c4656b7432`
- Frozen base: `8712063e93e63edf864a293d739ab2cc75293052`
- Training: Vergil, *Aeneid*, 1,500 rows / 55,634 letters / 9,419 words.
- Test: Tacitus, *Agricola*, first 30 eligible sections / 5,886 letters / 944 words.
- Seeds: 19, 2706, 20261216; these reuse the same 30 sections and are not 90 independent texts.

## Corrected metrics from the artifact

The results JSON contains 90 repeated runs per condition. Values below are read from the actual JSON, not inferred from the previous chat summary.

| Noise (deletion, insertion) | Linguistic exact-letter runs | Letter error rate | Word error rate | Word-boundary F1 | Word-span F1 |
|---|---:|---:|---:|---:|---:|
| 0%, 0% | 89/90 | 0.0001133 | 0.7009 | 0.5996 | 0.3641 |
| 10%, 0% | 82/90 | 0.0007930 | 0.7023 | 0.5989 | 0.3626 |
| 0%, 10% | 77/90 | 0.0016420 | 0.7013 | 0.5939 | 0.3608 |
| 25%, 0% | 69/90 | 0.0026050 | 0.7052 | 0.5959 | 0.3595 |
| 0%, 25% | 72/90 | 0.0024920 | 0.7013 | 0.5980 | 0.3627 |
| 25%, 25% | 45/90 | 0.0067960 | 0.7076 | 0.5931 | 0.3552 |

At zero noise, uniform selection recovered 48/90 exact letter strings (LER 0.0065693), known cryptographic weighting 59/90 (LER 0.0038509), and linguistic weighting 89/90 (LER 0.0001133). The oracle recovered 90/90 letters.

Crucially, **all four strategies recovered 0/90 exact word sequences**. Even the oracle plaintext-letter stream has word error rate 0.7002, word-boundary F1 0.6000, and word-span F1 0.3648 under the supplied segmentation procedure. Thus the severe word-boundary failure is not caused by the letter inverse alone; the lexicon/segmentation stage itself fails on these held-out passages.

## Interpretation and limitations

1. This is a simplified fixed-digraph transfer channel with independently varied deletion/insertion of interglyph spaces, **not a full Naibbe cipher inversion and not a test on any Voynich folio**.
2. The linguistic model transfers from Vergil to Tacitus for letter recovery in this synthetic channel. That result does not establish semantic recovery.
3. Repeated seeds reuse the same 30 held-out sections; report 90 runs as repeated stochastic trials, not 90 independent documents.
4. The artifact's top-level `deletedSpaces`/`insertedSpaces` fields are zero-noise aggregates; the per-condition records carry the actual counts (e.g. 894 deletions at 10%, 4,156 insertions at 10%, 2,242 deletions and 10,292 insertions at 25%/25%).
5. The word-segmentation baseline needs a separate positive-control analysis before any interpretation about the intrinsic difficulty of word recovery in Naibbe.

**Decision:** retain the negative result. Do not count this artifact audit as a new EXP. Next useful calculation is to improve and independently validate the word-boundary decoder on known plaintext with the exact same character stream, then run a fresh author/work split and only afterwards consider Voynich folios. Do not tune on Cicero or on reserved Voynich folios.
