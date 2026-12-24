# Naibbe independent-author control: Vergil → Tacitus Agricola (2026-12-24)

**Status:** completed, reproducible diagnostic; no EXP number assigned (EXP numbering remains frozen). This is a simplified fixed-digraph Naibbe-derived control, not a full Naibbe replication and not a Voynich test.

## Provenance and execution

- Successful GitHub Actions run: [51679411311](https://github.com/kyrian20/voynich-autoexploration/actions/runs/51679411311), run 3; completed/success.
- Executed commit: [98ac71321f4566015cf8132e2828878791e93a2a](https://github.com/kyrian20/voynich-autoexploration/commit/98ac71321f4566015cf8132e2828878791e93a2a).
- Runner: `research/2026-12-24-naibbe-tacitus-independent-space-noise/run.js`.
- Workflow: `.github/workflows/naibbe-tacitus-independent-space-noise.yml`.
- Exact command:
  `node research/2026-12-24-naibbe-tacitus-independent-space-noise/run.js /tmp/naibbe-tacitus/tables.csv /tmp/naibbe-tacitus/aeneid.xml /tmp/naibbe-tacitus/tacitus.xml`
- The workflow ran the command twice and verified byte-identical `result.json` and `rerun.json`.
- Artifact: [naibbe-tacitus-independent-space-noise](https://github.com/kyrian20/voynich-autoexploration/actions/runs/51679411311/artifacts/17806307988), ID `17806307988`; archive SHA-256 `619b50db2c023a053739c6027f66d2051f53e9d01628efd56ce7cf0453483065`.
- SHA-256 runner: `ccc1f6e9efc7af080ff1af046c4e0a2f83da47d17ff2f15b7e6cd7a845e0394b`.
- SHA-256 result JSON: `b51446c7827119e212dbcfe696f08e18605ce8b011916c785c2808579c3901ae`.
- SHA-256 Naibbe table CSV: `4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec`.
- SHA-256 Aeneid input: `09487e651b9d8407ca7677152d006b974c88080129c8f70c3ad1227ae316499e`.
- SHA-256 Tacitus input: `c6ed0dbc08ef63e3291468445fa3e489356b66faf3dfa9018ee5471228210676`.

## Sources and license

- Naibbe table source: `greshko/naibbe-cipher`, pinned commit `5145f526b52741a6dca14201147f687e62c7162e`; table blob `5cd34fb81d80faf3b4d57dbf1719c05ffde25302`; upstream MIT license. Context reference: `aaf31b50f549b7f987a9c20e24f420c4656b7432`.
- Latin texts: `PerseusDL/canonical-latinLit`, commit `ec4cd4eacc2fb15239e769bb45e8cc4770ee2412`, CC BY-SA 4.0 as declared in the TEI headers.
- Training: Vergil, *Aeneid*, source blob `6f47ddf62b02aeb268f3dd6fca1eb3761e7ca407`; first 1,500 eligible rows (55,634 letters; 9,419 words).
- Held-out test: Tacitus, *Vita Agricolae*, editor Henry Furneaux, Clarendon Press 1899–1900; TEI source blob `2c1cd209eee8bfec93ea621927c2f80197b702ff` (confirmed in the pinned Perseus tree); first 30 eligible sections (5,886 letters; 944 words). The TEI header explicitly declares CC BY-SA 4.0.

## Frozen protocol

- Three seeds: 19, 2706, 20261216. Each seed reuses the same 30 Tacitus sections; 90 repetitions are not 90 independent texts.
- Independent inter-glyph space deletion/insertion grid: (pDelete,pInsert) = (0,0), (0.10,0), (0,0.10), (0.25,0), (0,0.25), (0.25,0.25).
- Compared seeded uniform inverse sampling, probability-weighted inverse ranking, and an Aeneid-trained character-transition language prior. The decoder is told the true noise rates and fixed digraph rule.
- Metrics kept separate: letter edit error, word edit error, glyph-boundary F1, word-boundary F1 and word-span F1.

## Results

All figures below aggregate 90 passage-runs per condition. Exact word recovery was 0/90 for every zero-noise decoder, including the letter oracle.

| Zero-noise decoder | Letter error | Word error | Glyph-boundary F1 | Word-boundary F1 | Word-span F1 |
|---|---:|---:|---:|---:|---:|
| Uniform random | 0.657% | 71.22% | 1.000 | 0.591 | 0.356 |
| Probability-weighted | 0.385% | 70.66% | 1.000 | 0.597 | 0.360 |
| Linguistic prior | 0.011% | 70.09% | 1.000 | 0.600 | 0.364 |
| Letter oracle | 0.000% | 70.02% | 1.000 | 0.600 | 0.365 |

| Space noise | Decoder | Letter error | Word error | Glyph-boundary F1 | Word-boundary F1 | Word-span F1 |
|---|---|---:|---:|---:|---:|---:|
| 10% deletion | Weighted | 0.906% | 71.43% | 0.995 | 0.594 | 0.353 |
| 10% deletion | Linguistic | 0.079% | 70.23% | 0.999 | 0.599 | 0.363 |
| 10% insertion | Weighted | 2.090% | 71.43% | 0.990 | 0.451 | 0.247 |
| 10% insertion | Linguistic | 0.164% | 70.13% | 0.999 | 0.594 | 0.361 |
| 25% deletion | Weighted | 1.693% | 72.07% | 0.986 | 0.588 | 0.346 |
| 25% deletion | Linguistic | 0.261% | 70.52% | 0.997 | 0.596 | 0.360 |
| 25% insertion | Weighted | 2.294% | 71.89% | 0.984 | 0.485 | 0.273 |
| 25% insertion | Linguistic | 0.249% | 70.13% | 0.997 | 0.598 | 0.363 |
| 25% + 25% | Weighted | 4.598% | 74.26% | 0.959 | 0.401 | 0.209 |
| 25% + 25% | Linguistic | 0.680% | 70.76% | 0.993 | 0.593 | 0.355 |

## Interpretation

1. The Aeneid-trained character prior transfers very well for **letter recovery** in this synthetic fixed-digraph channel, even on Tacitus: 89/90 exact letter strings at zero noise and 45/90 at 25% deletion plus 25% insertion.
2. This does **not** transfer to words. Word error remains about 70% even with oracle-perfect letters; exact fully spaced passages are 0/90. The main bottleneck is segmentation, not character recovery.
3. Insertions harm the probability-weighted decoder more than deletions in this setup. At 10% insertion, weighted letter error is 2.09% versus 0.91% for 10% deletion; the language prior is substantially more robust.
4. Uniform here is actual seeded random inverse sampling. Do not confuse it with the separate blind-inverse Caesar→Virgil script's earlier `uniform` mode, which an audit found to be lexicographic tie-breaking and therefore an invalid random baseline.
5. The result is a new held-out-author diagnostic, not evidence that the Voynich is Latin or uses Naibbe.

## Failure and correction

- First workflow attempt [51679245124](https://github.com/kyrian20/voynich-autoexploration/actions/runs/51679245124) failed because the generated TEI regex had double-escaped backslashes and Node parsed invalid regex flags.
- Corrected the parser in commit `51455e803a6a9cecca6d75da8d3af4b8aafeffcf`.
- A subsequent run computed successfully but exposed a stale output label (“Sallust”) despite reading Tacitus input. Corrected the label in commit `98ac71321f4566015cf8132e2828878791e93a2a`.
- Final run 3 above passed, including the corpus assertions, two identical computations and artifact upload. No failed output was promoted as a scientific result.

## Limitations and next action

- This is a **simplified fixed-digraph Naibbe-derived toy encoder**, not the complete published Naibbe state machine: it does not model the full deck state or variable unigram/bigram respacing.
- The inverse is told the true space-noise rates and fixed digraph rule; the language decoder is therefore not blind to the channel.
- Three seeds reuse the same 30 Tacitus sections.
- Word-boundary and word-span F1 use absolute plaintext offsets and are conservative when letter lengths differ.
- No Voynich folio was evaluated; no plaintext or translation was recovered.
- Next: do not expand this toy grid further. Repair the oracle word-segmentation bottleneck with a preregistered independent Latin and Italian corpus split, then implement and test the full pinned Naibbe forward/inverse before any reserved-folio evaluation.
