# Naibbe–Sallust independent-space artifact audit — 2026-12-23

## Scope and provenance

This is an audit/recovery of existing GitHub Actions outputs, not a new experiment and not a full Naibbe decipherment.

- Workflow: `.github/workflows/naibbe-sallust-independent-space-noise.yml`
- Successful run: https://github.com/kyrian20/voynich-autoexploration/actions/runs/51163422193
- Run head: `2bde0183cc2aa98607ec93e1173f35c89a697ccf`
- Artifact: `naibbe-sallust-independent-space-noise`, artifact ID `17591633301`
- Frozen base: `8712063e93e63edf864a293d739ab2cc75293052`
- Naibbe table source ref: `5145f526b52741a6dca14201147f687e62c7162e`
- Context ref: `aaf31b50f549b7f987a9c20e24f420c4656b7432`
- Training: Vergil, *Aeneid*, 1,500 rows / 55,634 letters / 9,419 words.
- Held-out test: Sallust, *Catilina*, first 30 eligible sections / 3,695 letters / 646 words.
- Seeds: 19, 2706, 20261216. The same 30 sections are reused; 90 repetitions are not 90 independent texts.

The workflow verifies source blobs before execution:
- Naibbe tables blob: `5cd34fb81d80faf3b4d57dbf1719c05ffde25302`
- Aeneid blob: `6f47ddf62b02aeb268f3dd6fca1eb3761e7ca407`
- Sallust blob: `24f549cff472edfc16ec452aa49766de53429f3c`

Artifact SHA-256 values:
- `run.js`: `d1eff28f81d0528828c5963428bf13120273c9052ebd5ccf51ac002dd4261647`
- `result.json`: `afcf6dee69bcfc9ed36efaa9c3ae6c718be06a1836085ae48b941f8ce35c0671`
- Naibbe tables: `4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec`
- Aeneid input: `09487e651b9d8407ca7677152d006b974c88080129c8f70c3ad1227ae316499e`
- Sallust input: `a822a627901ca9b9d31d6dee3e229f2f939b6a2bb1795c837624ccd16831de80`

## Recovered results

Each configuration reports 90 repeated decodes.

| Decoder / condition | Exact letters | Letter error rate | Word error rate | Glyph-boundary F1 | Word-boundary F1 |
|---|---:|---:|---:|---:|---:|
| Uniform, no space noise | 54/90 | 0.00884 | 0.62126 | 1.0000 | 0.6903 |
| Known-weighted, no noise | 60/90 | 0.00631 | 0.61662 | 1.0000 | 0.6929 |
| Linguistic-known, no noise | 82/90 | 0.00144 | 0.61146 | 1.0000 | 0.6975 |
| Linguistic-known, 10% deletions | 74/90 | 0.00320 | 0.6125 | 0.9982 | 0.6964 |
| Linguistic-known, 10% insertions | 76/90 | 0.0025 | 0.6135 | 0.9985 | 0.6958 |
| Linguistic-known, 25% deletions | 68/90 | 0.00487 | 0.61610 | 0.9962 | 0.6938 |
| Linguistic-known, 25% insertions | 67/90 | 0.00469 | 0.61507 | 0.9963 | 0.6771 |
| Linguistic-known, 25% deletions + insertions | 46/90 | 0.01209 | 0.62797 | 0.9879 | 0.6661 |
| Known-weighted, 25% deletions + insertions | 10/90 | 0.05530 | 0.66202 | 0.9547 | 0.4900 |

The artifact's oracle has 90/90 exact letter recoveries but still 0 exact word sequences under the evaluated segmentation metric. This illustrates that letter recovery and word-boundary recovery are distinct.

## Interpretation and limitations

1. **Important limitation:** the workflow explicitly describes this as a *toy encoder*: it pairs plaintext letters from the start and emits them independently using known Naibbe options. It is not a full implementation/inversion of Naibbe and does not model historical Voynich spacing.
2. The linguistic decoder is supplied the true noise rate and fixed digraph rule. This is an oracle-like advantage, not a blind decoder.
3. The 90 repetitions reuse the same 30 Sallust sections and three seeds; they are not 90 independent held-out documents.
4. Word error remains about 0.61 even where letter recovery is strong. Exact letters do not imply correct words or recovered meaning.
5. The combined 25% insertion/deletion condition substantially degrades all decoders; the linguistic-known variant falls to 46/90 exact letters and word-boundary F1 0.666.
6. No Voynich folio was evaluated. No translation or decipherment is claimed.

## Next falsifiable step

Do not repeat this toy pilot. Implement a full forward Naibbe encoder and independent inverse under the pinned source, with the same held-out-author split, and prove round-trip correctness before introducing space noise. Then compare uniform, cryptographic and linguistic decoders without giving the decoder the true noise rate. Keep letters, glyph boundaries and word boundaries as separate endpoints. Freeze predictions before any Voynich folio evaluation.

## Self-audit

- **Target-awareness:** fixed digraph mapping and known noise rate are supplied to the current decoder; results are conditional on these advantages.
- **Feature-destroying implementation:** not applicable to this artifact audit; no Voynich structural feature was tested.
- **Extrapolation:** conclusions are limited to this simplified encoder, these corpora, and this six-condition space-noise grid.
- **Negative-result scope:** no exact words were recovered in the reported configurations; this is a segmentation failure of the toy pipeline, not evidence against Naibbe generally.
- **Control behavior:** the oracle correctly recovers letters but not spaces; the linguistic-known decoder outperforms uniform and known-weighted in this setup. These are expected only within the toy model and must not be generalized to full Naibbe.
