# Naibbe Sallust full inverse/noisy-space artifact audit — 2026-12-29

## Execution and provenance
- GitHub Actions run: https://github.com/kyrian20/voynich-autoexploration/actions/runs/52417556425
- Run conclusion: success; workflow `.github/workflows/naibbe-sallust-full-inverse-noise.yml`
- Evaluated commit: `e01bbcdae26f24a6321b8ed88d905f13a648e890`
- Artifact: `naibbe-sallust-full-inverse-noise`, ID `18100913889`
- Artifact digest (GitHub): `sha256:eab523e72d2d2becfb61fcfdf378e131b298c517c445acf6a7a6ce9128b5f996`
- Internal output SHA-256: `a513be65d8cee6003707666f3dcd5f9f2b8891bb324b67ed11c3d0e7253dde71`
- The artifact's `result.json` and `rerun.json` are byte-identical; `hashes.txt` records all input/script hashes.
- Naibbe upstream: `5145f526b52741a6dca14201147f687e62c7162e`; contextual comparator: `aaf31b50f549b7f987a9c20e24f420c4656b7432`.
- Table SHA-256 `4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec`; implementation SHA-256 `8a28fc7677a9a117ad79e8060b42059eb17069bea58d82ccf7ef1f0747ea06b7`.
- Training: Caesar, *De bello Gallico*, 500 lines, 4,981 words, 29,271 letters. Test: Sallust, *Bellum Catilinae*, 10 sections, 224 words, 1,242 letters. Seeds 19, 2706, 20261226 reuse the same 10 sections.

## Results
Exact-letter lines out of 30; word-boundary F1; exact word-span F1.

| Independent space channel (delete, insert) | Uniform | Crypto-weighted | Language-weighted |
|---|---:|---:|---:|
| (0, 0) | 30; .737; .521 | 30; .737; .521 | 30; .737; .521 |
| (0, .10) | 0; .167; .072 | 4; .315; .190 | 24; .675; .475 |
| (0, .25) | 0; .164; .040 | 2; .269; .156 | 22; .668; .472 |
| (.10, 0) | 0; .228; .090 | 25; .689; .487 | 24; .705; .497 |
| (.25, 0) | 0; .171; .054 | 16; .643; .450 | 20; .679; .477 |
| (.25, .25) | 0; .129; .030 | 1; .299; .180 | 14; .639; .441 |

At zero noise, the three inverse strategies tie because the known boundaries and block rule identify the plaintext letters. Under insertion/deletion, the language-weighted model generally improves letter recovery, but word recovery remains poor: word error rates remain about 59–61% in the language-weighted noisy conditions. Even the oracle letters/segmentation diagnostics do not establish whole-word or phrase recovery.

## Interpretation and limits
- This is a useful independent-author transfer control (Caesar training, Sallust test), with insertion and deletion treated separately.
- It is a synthetic known-plaintext-family benchmark, not a key search on Voynich and not a test of any Voynich folio.
- The inverse marginalizes card weights; it does not infer evolving deck order/state. It excludes ambiguous bigram decompositions in the upstream UNAMBIGUOUS mode.
- Noise rates and the fixed two-letter block rule are supplied to the decoder. Therefore the benchmark is easier than blind mechanism discovery.
- Three seeds reuse ten passages; 90 repetitions are not 90 independent texts.
- High letter accuracy is not phrase recovery. Word-boundary F1 and word-span F1 remain modest.
- No new EXP number is assigned; this is an artifact audit, not a new experiment.

## Next action
Use the existing Tacitus independent-space-noise workflow, with Aeneid training and Tacitus *Agricola* holdout, to test a genuinely different author and the same independent insertion/deletion grid. The workflow is `.github/workflows/naibbe-tacitus-independent-space-noise.yml`, with `workflow_dispatch` and a push path trigger. Its script is `research/2026-12-24-naibbe-tacitus-independent-space-noise/run.js`. At this audit time no run for that workflow was found in the latest Actions run listing; the workflow trigger is not exposed by the connected GitHub actions, so execution remains pending. Do not count this dispatch/preparation as an experiment.
