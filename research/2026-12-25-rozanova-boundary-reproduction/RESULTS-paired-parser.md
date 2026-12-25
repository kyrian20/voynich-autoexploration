# Rozanova–Temerev paired parser reproduction — completed
**Date:** 2026-12-25  
**Run:** https://github.com/kyrian20/voynich-autoexploration/actions/runs/51842736897  
**Repository commit:** `212d02dee2cea604bface3b154bb6b74cc519fa2`  
**Upstream archive commit:** `956a7c4fc39981f4d116fa3f4edfccce6d065571`  
**Artifact:** ID `17870579165`, name `rozanova-temerev-space-sensitivity`, digest `sha256:d0a0ed7c0bdd72a9a3276c81b3faf831e8d3fc6e7a1ec9b5b40b4790dbb5acf2`  
**Upstream JSON SHA-256:** `9b97dddec6e604fbc297e2ec904f66294703438c9e40378e3f66ba549bab8f6d`  
**IVTFF-corrected JSON SHA-256:** `cfc00cc0de2fa299c4b96485bc7ecc6de68d56b1207bf1cc6c6133438e5be9f1`  
**Status:** both full 50-randomization arms completed successfully; hashes and environment archived.

## Paired results

| Measure | Upstream parser | IVTFF-space-preserving parser |
|---|---:|---:|
| Usable paragraph lines | 3,950 | 3,951 |
| Skipped lines | 180 | 179 |
| Glyphs | 166,280 | 166,291 |
| Separators | 28,797 | 29,518 |
| LOO boundary explained share | 71.85% | 73.80% |
| LOO AUC | 0.97995 | 0.982 |
| Positive quire folds | 16/16 | 16/16 |

The second arm makes the minimal parser correction required by IVTFF: replace `<->` and `<~>` with a word-space separator before removing other inline markup. The upstream arm remains unmodified and is preserved as the faithful source reproduction.

## Findings that survive the correction

1. **Strong out-of-quire separator predictability remains.** Flanking glyph pairs explain 71.9–73.8% of baseline uncertainty in whether a separator occurs, with AUC 0.980–0.982 and positive effects in all 16 quire folds. This is a reproducible local association, not proof that the separators are linguistic word spaces.
2. **Certain and uncertain separators remain very different.** In the erased-boundary BPE analysis, learned units cross certain separators at 1.54%, 2.50% and 3.37% for k=32, 64 and 128; they cross uncertain separators at 14.98%, 20.30% and 26.38%. These rates are unchanged to the reported precision by the drawing-space correction.
3. **Observed separators outperform the placement nulls on the reported BPE gap.** At k=64 the observed gap is 1.049 in both arms, versus 1.241–1.244 for uniform-random placement and 1.271–1.278 for length-permuted placement. Erasing all separators yields 1.072. At k=32 the observed gap is 1.102, erased 1.115, random 1.247–1.250 and length-permuted 1.220–1.229.
4. **The parser correction does not overturn the paper's main qualitative conclusions.** It changes 721 separator positions and 11 glyphs, but the boundary prediction, crossing contrast and BPE ordering remain stable.

## Interpretation and limitations

- The high AUC means separator occurrence is predictable from adjacent glyphs in this transliteration. It could reflect positional/graphotactic structure or a transcription convention; it does not identify a plaintext word boundary.
- The difference between certain and uncertain separator crossing is strong, but the uncertain class is heterogeneous and must not be collapsed into a single "no space" category.
- BPE is a learned segmentation procedure. Its units are not automatically Voynich graphemes, cipher chunks or words.
- The control rates at k=64 remain Latin 15.52%, deterministic verbose 12.36%, homophonic verbose 3.75%; these controls are informative but do not span the richer Averyanov workshop-cipher family.
- This is a reproduction of one published analysis on one transcription, not an independent image-level audit and not a decipherment. The archive's image-coordinate and direct-pixel claims still require separate licensed-image reproduction.

## Consequence for our own experiments

- Use `scripts/ivtff_lossless.py` as the primary parser. It already classifies `<->` and `<~>` as `drawing_space` and preserves their source spans.
- Mark legacy `exp_170`, `exp_171`, `exp_172`, `exp_176` and `exp_177` parsing as unsuitable for new claims until rerun. All five contain the same period-only/prefix-regex tokenization pattern. The downstream parameter studies `exp_178`–`exp_185` reuse hard-coded targets or outputs derived from this family, so their generator-side results are not automatically void but must be re-evaluated against corrected manuscript targets. On our ZL3b file, their `text.split('.')`/prefix-regex parser drops the first word on all **740** paragraph-start lines because it begins with `<%>`; leaves the paragraph-end marker attached to final tokens (masking **48** final `-am` forms); and merges **670** alphanumeric spans across drawing-space markers. This directly contaminates line-initial, line-final and word/bigram metrics. The newer common battery uses the lossless parser and is not affected by this specific bug.
- The newer `common_battery_2026_10_22` already uses the lossless parser and a separate comma split/join sensitivity. Its result is still NEGATIVE for discrimination because the word-permutation control passes the four-metric primary; it is not evidence for Naibbe.
- Next model experiment: rerun the Naibbe controls using the corrected boundary layer, include Averyanov's reuse/sandhi/noise components as separate ablations, and evaluate on many held-out physical bifolia. Keep the 78-card and 52-card Naibbe variants distinct.

No plaintext recovered.
