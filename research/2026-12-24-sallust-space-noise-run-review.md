# Sallust independent space-noise pilot — run review (2026-12-24)

Status: completed and reproducible GitHub Actions run; **not a full Naibbe reproduction and not a Voynich test**. No EXP number assigned because the experiment register still freezes new numeric IDs pending historical reconciliation.

## Frozen design and provenance

- Workflow run: https://github.com/kyrian20/voynich-autoexploration/actions/runs/51537173966 (run #5; completed, success).
- Commit that triggered the run: `dceb71ec9094a91a3d889fccf03a728eef268f39`.
- Independent checker run: https://github.com/kyrian20/voynich-autoexploration/actions/runs/51537174067 (completed, success).
- Script: `research/2026-12-22-naibbe-sallust-independent-space-noise/run.js`; SHA-256 `d1eff28f81d0528828c5963428bf13120273c9052ebd5ccf51ac002dd4261647`.
- Frozen model source reference: `5145f526b52741a6dca14201147f687e62c7162e`; contextual reference: `aaf31b50f549b7f987a9c20e24f420c4656b7432`; frozen baseline `8712063e93e63edf864a293d739ab2cc75293052`.
- Pinned Naibbe table blob: `5cd34fb81d80faf3b4d57dbf1719c05ffde25302`; training Aeneid blob: `6f47ddf62b02aeb268f3dd6fca1eb3761e7ca407`; test Sallust blob: `24f549cff472edfc16ec452aa49766de53429f3c`. Workflow verifies all three Git blob hashes before execution.
- Training: Vergil, *Aeneid*, first 1,500 eligible rows (55,634 letters; 9,419 words). Test: Sallust, *Bellum Catilinae*, first 30 eligible sections (3,695 letters; 646 words).
- Seeds 19, 2706, 20261216. The same 30 test sections are reused across seeds; 90 decodings are repeated trials, not 90 independent texts.
- Six independent space-noise conditions: no noise; 10% and 25% deletion; 10% and 25% insertion; 25% deletion + 25% insertion.

## Results

Rates below are edit rates (lower is better); F1 values are boundary/span recovery (higher is better). Each cell is weighted-only / linguistic-prior Viterbi.

| Space noise | Letter error | Word error | Glyph-boundary F1 | Word-boundary F1 | Word-span F1 |
|---|---:|---:|---:|---:|---:|
| 0% / 0% | 0.0063 / 0.0014 | 0.6166 / 0.6115 | 1.0000 / 1.0000 | 0.6929 / 0.6975 | 0.4725 / 0.4790 |
| 10% deletion | 0.0121 / 0.0032 | 0.6207 / 0.6125 | 0.9947 / 0.9982 | 0.6909 / 0.6964 | 0.4681 / 0.4768 |
| 10% insertion | 0.0244 / 0.0025 | 0.6347 / 0.6135 | 0.9882 / 0.9985 | 0.5086 / 0.6958 | 0.3300 / 0.4766 |
| 25% deletion | 0.0198 / 0.0049 | 0.6342 / 0.6161 | 0.9863 / 0.9962 | 0.6829 / 0.6938 | 0.4551 / 0.4723 |
| 25% insertion | 0.0307 / 0.0047 | 0.6398 / 0.6151 | 0.9805 / 0.9963 | 0.5607 / 0.6771 | 0.3687 / 0.4624 |
| 25% + 25% | 0.0553 / 0.0121 | 0.6620 / 0.6280 | 0.9547 / 0.9879 | 0.4900 / 0.6661 | 0.3041 / 0.4464 |

Zero-noise letter-exact decodings: uniform 54/90; weighted 60/90; linguistic-prior 82/90; oracle 90/90. Exact word-sequence recovery was 0/90 for every decoder, including oracle, under the separately applied Aeneid lexicon segmenter. This exposes a major limitation of the current word-level scoring/segmentation stage; it must not be hidden by the strong letter metric.

## Interpretation and limitations

1. On this simplified transfer task, the linguistic prior is more robust than weighted-only decoding under the tested space insertion/deletion grid. This is a result about this toy encoder and these fixed corpora only.
2. Glyph-boundary recovery remains high, while word-boundary and word-span recovery degrade markedly under inserted spaces for weighted-only decoding. The linguistic prior reduces but does not remove that degradation.
3. The encoder emits fixed digraphs from known Naibbe options; the decoder is told the true noise rates and the fixed digraph rule. It is not the complete Naibbe cipher, does not model historical Voynich spacing, and does not establish that the Voynich is Latin or enciphered.
4. No Voynich folio was evaluated. No translation or decipherment claim follows.
5. The 90 trials reuse the same 30 sections and three seeds; they are not independent author-level samples. Word-boundary/span F1 use absolute plaintext offsets and are conservative when letter lengths differ.

## Reproducibility

The workflow ran the script twice and required byte-identical JSON output. Both `result.json` and `rerun.json` have SHA-256 `afcf6dee69bcfc9ed36efaa9c3ae6c718be06a1836085ae48b941f8ce35c0671`; `cmp` passed. Artifact ZIP SHA-256: `d99d9276795b7233b055dc6746b796ac3ef41cefb43fbc4eb744b39cce010d0e`.

## Next falsifiable step

Keep this method and parameter grid frozen. Run an additional independent Latin author as a fresh held-out test, without changing the model or thresholds; report letters, glyph boundaries, word boundaries and exact word sequences separately. Before extending the model, audit why exact word recovery is 0/90 even for the oracle and define a word-scoring measure that does not let the Aeneid lexicon segmenter obscure the letter-level result. Do not tune against Sallust after this run.
