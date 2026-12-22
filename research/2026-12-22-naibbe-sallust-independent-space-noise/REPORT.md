# Naibbe Sallust — independent insertion/deletion of spaces (2026-12-22)

**Status:** completed, reproducible diagnostic; no EXP number assigned (EXP numbering remains frozen). This is a follow-up to the symmetric space-noise pilot. It is not a full Naibbe replication, not a Voynich folio test, and not a decipherment.

## Question and frozen design

Does treating deleted and inserted inter-glyph spaces as separate error processes change recovery differently?

- Training: Vergil, *Aeneid*, first 4,000 source lines; 1,500 eligible rows, 9,419 words, 55,634 letters.
- Held-out test: Sallust, *Bellum Catilinae*, first 30 eligible sections; 646 words, 3,695 letters.
- Each cell: 3 fixed seeds (19, 2706, 20261216) × 30 test sections = 90 repeated passage-runs. Seeds reuse the same 30 sections; they are not 90 independent texts.
- Independent channel grid: (pDelete, pInsert) = (0,0), (0.10,0), (0,0.10), (0.25,0), (0,0.25), (0.25,0.25).
- Compared the crypto-weighted decoder with a character-transition language-prior decoder. The latter is a character bigram prior trained on Aeneid, not the morphology proxy from the separate Vitruvius oracle.
- Metrics are separate: letter edit error, word edit error, glyph-boundary F1, word-boundary F1 and word-span F1. The channel rates are supplied to the decoder (oracle-known), not estimated blindly.

## Provenance and reproducibility

- Workflow run [51163389693](https://github.com/kyrian20/voynich-autoexploration/actions/runs/51163389693), run 3: **completed / success**.
- Execution commit: [895151693fc94479ffba2bc066e9dd1083ceba76](https://github.com/kyrian20/voynich-autoexploration/commit/895151693fc94479ffba2bc066e9dd1083ceba76).
- Workflow: `.github/workflows/naibbe-sallust-independent-space-noise.yml` (blob `553a235e9b6f3e519d628893658aeb7a580bdcf0`).
- Runner: `research/2026-12-22-naibbe-sallust-independent-space-noise/run.js` (Git blob `14d87384c4f0021781ece7303544af4c8d2b8504`; SHA-256 `660100252a8a87311090d2f091e2acf29ea2adb2e89bade3c3f3b64eb6656814`).
- Command:
  `node research/2026-12-22-naibbe-sallust-independent-space-noise/run.js /tmp/naibbe-independent-space/tables.csv /tmp/naibbe-independent-space/aeneid.xml /tmp/naibbe-independent-space/sallust.xml`
- The workflow ran the command twice; `result.json` and `rerun.json` are byte-identical.
- Artifact [naibbe-sallust-independent-space-noise](https://github.com/kyrian20/voynich-autoexploration/actions/runs/51163389693/artifacts/17592455467), ID `17592455467`, archive SHA-256 `64b2f289e109d13618545c8d6d0fec4cf996da393e88986d43a6d74def5943e8`.
- Result JSON SHA-256: `afcf6dee69bcfc9ed36efaa9c3ae6c718be06a1836085ae48b941f8ce35c0671`; rerun has the same hash.
- Input hashes: Naibbe tables `4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec`; Aeneid input `09487e651b9d8407ca7677152d006b974c88080129c8f70c3ad1227ae316499e`; Sallust input `a822a627901ca9b9d31d6dee3e229f2f939b6a2bb1795c837624ccd16831de80`.
- Naibbe source pinned to `greshko/naibbe-cipher` commit `5145f526b52741a6dca14201147f687e62c7162e`; table blob `5cd34fb81d80faf3b4d57dbf1719c05ffde25302`. Upstream LICENSE is MIT; citation: Greshko (2025), *The Naibbe cipher*, Cryptologia, DOI 10.1080/01611194.2025.2566408.
- Latin source repository: PerseusDL `canonical-latinLit`, commit `ec4cd4eacc2fb15239e769bb45e8cc4770ee2412`; source blobs Aeneid `6f47ddf62b02aeb268f3dd6fca1eb3761e7ca407`, Sallust `24f549cff472edfc16ec452aa49766de53429f3c`; source collection license recorded as CC BY-SA 4.0.

## Results

All figures aggregate 90 passage-runs per condition.

| Condition | Decoder | Letter error | Word error | Glyph-boundary F1 | Word-boundary F1 | Word-span F1 | Deleted spaces | Inserted spaces |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| No noise | Crypto-weighted | 0.63% | 61.66% | 1.000 | 0.693 | 0.473 | 0 | 0 |
| No noise | Character LM | 0.14% | 61.15% | 1.000 | 0.697 | 0.479 | 0 | 0 |
| 10% deletion only | Crypto-weighted | 1.21% | 62.07% | 0.995 | 0.691 | 0.468 | 591 | 0 |
| 10% deletion only | Character LM | 0.32% | 61.25% | 0.998 | 0.696 | 0.477 | 591 | 0 |
| 10% insertion only | Crypto-weighted | 2.44% | 63.47% | 0.988 | 0.509 | 0.330 | 0 | 2,600 |
| 10% insertion only | Character LM | 0.25% | 61.35% | 0.999 | 0.696 | 0.477 | 0 | 2,600 |
| 25% deletion only | Crypto-weighted | 1.98% | 63.42% | 0.986 | 0.683 | 0.455 | 1,420 | 0 |
| 25% deletion only | Character LM | 0.49% | 61.61% | 0.996 | 0.694 | 0.472 | 1,420 | 0 |
| 25% insertion only | Crypto-weighted | 3.07% | 63.98% | 0.981 | 0.561 | 0.369 | 0 | 6,548 |
| 25% insertion only | Character LM | 0.47% | 61.51% | 0.996 | 0.677 | 0.462 | 0 | 6,548 |
| 25% deletion + insertion | Crypto-weighted | 5.53% | 66.20% | 0.955 | 0.490 | 0.304 | 1,420 | 6,548 |
| 25% deletion + insertion | Character LM | 1.21% | 62.80% | 0.988 | 0.666 | 0.446 | 1,420 | 6,548 |

### Interpretation

1. **Insertion is more damaging than deletion in this layout.** At the same per-gap rate of 10%, the sample contains 2,600 inserted spaces but 591 deleted spaces because there are many more non-boundary gaps than true boundaries. This is a property of the gap population, not a claim that insertion is intrinsically more likely in historical material.
2. **The character LM is substantially more robust than crypto-only ranking** under this known-rate channel. At 10% insertion, its letter error is 0.25% and word-boundary F1 0.696, compared with 2.44% and 0.509 for crypto-only. This is a model-specific control, not evidence that the plaintext is Latin.
3. **Glyph segmentation remains much stronger than word segmentation.** The glyph-boundary F1 stays near 1 while word-boundary F1 and word-span F1 degrade. Letter recovery and word recovery must therefore remain separate endpoints.
4. The zero-noise known-boundary baselines are not comparable to the noisy conditions as blind decoding: the decoder is given the true noise rates, and the no-noise case supplies the original glyph-boundary pattern.

## Failure and correction

Runs 1 and 2 completed the computation twice and produced byte-identical JSON, but the workflow failed in its post-computation display assertion because a JavaScript property name containing a decimal point was accessed with dot notation. The assertion was corrected to bracket notation. Run 3 completed successfully, including both repeated computations, the assertions and artifact upload. No result was counted from the failed workflow conclusions; the recovered artifact from run 1 was used only to diagnose the reporting bug and independently inspect the computed output.

## Scope and limitations

- This runner is explicitly a **simplified fixed-digraph Naibbe transfer**, not the complete published Naibbe encoder/decoder: plaintext is paired from the start in fixed digraphs, and the toy encoder samples table mappings independently. It does not reproduce the full 78-card deck state, variable unigram/bigram respacing or all upstream operational details.
- The language model is a character-transition model, not a morphology-aware word model. No morphology prior was integrated in this run.
- The decoder is told the true insertion/deletion rates. There is no estimation of unknown noise rates and no reserved Voynich folio is scored.
- Word-error rates remain high; no exact recovered words are reported. This does not constitute a reading or translation.
- Repeated seeds reuse the same 30 Sallust sections; the 90 runs are sensitivity repetitions, not independent samples.

## Self-audit

**Target-awareness:** The test corpus is not used to fit the Aeneid character model; the channel rates are predeclared. The decoder is given the true noise rates, so this is a known-channel diagnostic.

**Feature-destroying implementation:** The fixed-digraph simplification omits the full Naibbe deck and variable respacing; conclusions are limited to this simplified transfer. It does not test the complete cipher.

**Extrapolation:** Claims are restricted to the tested rates, Aeneid-to-Sallust split, three seeds and simplified channel.

**Negative-result scope:** No decipherment or word recovery claim. The crypto-only decoder degrades strongly under insertion noise; the character LM remains more robust within this synthetic test.

**Control behavior:** I expect zero-noise decoding to preserve the known glyph partition; it does. I expect insertion-only and deletion-only grids to produce different counts because the number of non-boundary gaps exceeds the number of true boundaries; the observed counts differ (2,600 vs 591 at 10%; 6,548 vs 1,420 at 25%). The matched-rate combined condition produces both kinds of errors.
