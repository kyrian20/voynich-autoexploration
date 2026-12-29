# Artifact audit — residual-order integrated run 52473095504

Date: 2026-12-29. Scope: independent inspection of the already completed GitHub Actions artifact; this is an audit, not a new experiment and receives no EXP number.

## Provenance
- Run: https://github.com/kyrian20/voynich-autoexploration/actions/runs/52473095504
- Evaluated commit: 2f43cbfbbc4e7f3d3275e37b8db035c56fc14ec0
- Job: check, completed/success; 249 steps reported completed.
- Artifact: `residual-order-integrated-52473095504`, artifact ID 18125080899.
- ZIP SHA-256: aaf973bd6a3dd43351561850835713c39a26e905bedb957a41c3abc3ea81b113
- `residual_order_calibrated_results.json` SHA-256: f08ca6b5afe93ce28031d7395710499c50a3be2a36c3b54a0beec7508d6acde0
- `residual_order_results.json` SHA-256: b18d019c855671ab6d1d9e9f48c61bbf2ca2d16ea5bc091f6c8b9137baa056bb
- `reference_identity_audit.json` SHA-256: c6cad19f56d763b92a1ddd1b9fdc505c062d9c2bdf3bcd940a526779338e6272

## Reproduced scope and method
The integrated runner reproduced residual-order V1 and V2, with 14 unit tests passing. V2 calibrates interpolation weights on development groups only; 16 shuffled-training controls and 2,000 paired group-bootstrap resamples are reported. This is explicitly marked exploratory, not a preregistered confirmation. The test groups were already inspected in V1 and therefore are not a fresh blind holdout.

## Main result: V2 is not robust on Voynich views
The reported `real_minus_control_mean` and paired group-bootstrap intervals (all intervals include zero for Voynich) are:

| View | Vocabulary cap | Difference | 95% exploratory interval |
|---|---:|---:|---:|
| ZL3b split | none | +0.003588 | [-0.001362, +0.008997] |
| ZL3b split | 2,000 | +0.003315 | [-0.000304, +0.007178] |
| ZL3b joined | none | +0.002160 | [-0.003256, +0.008104] |
| ZL3b joined | 2,000 | -0.000677 | [-0.004292, +0.003698] |
| IT2a split | none | +0.003088 | [-0.002890, +0.009010] |
| IT2a split | 2,000 | +0.002213 | [-0.001650, +0.006803] |
| IT2a joined | none | +0.003088 | [-0.002890, +0.009010] |
| IT2a joined | 2,000 | +0.002213 | [-0.001650, +0.006803] |

The same metric is appreciably stronger in the natural-language controls:
- Caesar: +0.025546 (uncapped), interval [+0.014199, +0.042441]; +0.018624 (cap 2,000), interval [+0.010924, +0.029238].
- Dante: +0.008085 (uncapped), interval [+0.006406, +0.012861]; +0.018823 (cap 2,000), interval [+0.014519, +0.026148].

Interpretation: this residual-order predictor does not show a stable, robust signal on the Voynich views under its declared calibration, while it detects stronger structure in Caesar and Dante. It is not evidence that the Voynich is meaningless; the V1 protocol itself says its sensitivity failure blocks that inference, and V2 remains exploratory. Do not claim a positive linguistic signature from the small positive point estimates.

## Corpus identity gate
The identity audit flagged:
- `data/reference_corpora/latin/cicero_caesar_latin.txt`: empty (SHA-256 of empty file); blocked.
- `data/reference_corpora/latin/caesar_gallic_wars.txt`: actually an English translation; wrong language for Latin.
- `data/reference_corpora/latin/vulgate.txt`: Douay-Rheims English; wrong language for Latin.
- `data/reference_corpora/arabic/quran_arabic.txt`: actually Walt Whitman, *Drum-Taps* in English.
- `data/reference_corpora/english/kjv_bible.txt`: actually *The Book of Mormon* in English.
- Dante Italian and Caesar Latin source files had no contradictory headers but were not fully adjudicated by this audit.
- Cicero/English bilingual *De Officiis* requires a filter audit.

The workflow quarantined the empty Cicero/Caesar file. Do not reuse the mislabelled controls. The Caesar and Dante rows in this residual-order artifact are exploratory baselines only until full provenance, license, byte identity and language filtering are independently adjudicated.

## Next action
Do not rerun this same residual-order battery. Prioritize the existing Naibbe inverse pipeline with one language and genuinely distinct works, but first resolve the known Caesar/Italian corpus identity and licensing gates. Preserve the frozen Naibbe commits 5145f526b52741a6dca14201147f687e62c7162e and aaf31b50f549b7f987a9c20e24f420c4656b7432. A fresh blind author/work split must include explicit boundary insertion/deletion and separate letter, glyph-boundary and word-boundary metrics. No Voynich folio should be scored until predictions and split hashes are frozen.

## Status
Audit only. No new experiment counted. No manuscript plaintext recovered.
