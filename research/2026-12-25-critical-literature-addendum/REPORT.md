# Critical literature addendum — overlooked 2026 studies
**Date:** 2026-12-25  
**Purpose:** add high-impact papers surfaced by a second literature sweep. These papers materially change our experimental priorities. This is an intake summary; full methods, supplements, code, data, and revisions still require independent retrieval and reproduction.

## 1. Zhang & Sheng (25 Oct 2026): calibrated generative-model comparison
**Paper:** *Does the Voynich Manuscript Mean Anything? Calibrated Tests Find Little Trace of Language*  
**Preprint:** https://arxiv.org/abs/2610.34499

The authors compare executable generative accounts under a matched model budget and evaluate statistics not used for fitting. Their abstract reports:
- Timm–Schinner-style copying predicts the selected held-out statistics better than a single-key cipher.
- Multi-key ciphers (including switching between Currier A/B) and word-class/word-code models can perform similarly to copying on word statistics.
- Across 28 languages, line-level word-pair repetition is much stronger than in the Voynich; the manuscript shows roughly half the strength of the weakest comparison text.
- Their solvers do not recover readable text from the manuscript under tested letter-cipher, word-code, or short-code families; they cannot exclude a nomenclator with a second key and very high copying/miscopying.
- They stress that word statistics alone do not decide meaninglessness versus cipher.

**Why it matters:** this is a direct, recent challenge to simplistic cipher claims and a calibration framework. We must obtain the full paper, supplementary materials, exact source revision and data, then reproduce all model budgets, held-out statistics, language controls and solver success rates. Their negative decoding result is limited to tested cipher families and their solvers; it is not proof of no plaintext.

## 2. Rozanova & Temerev (17 Aug 2026): question the units themselves
**Paper:** *A Glyph Is Not a Letter, a Token Is Not a Word, a Space Is Not a Space*  
**Preprint:** https://arxiv.org/abs/2608.17096

The authors challenge three common assumptions: glyph=letter, space-delimited token=word, blank=word boundary. Their abstract reports:
- Glyph regularity is inconsistent with tested one-to-one substitution controls and instead suggests recurrent multi-symbol units.
- Token-to-token prediction is unusually weak compared with matched prose/cipher/pseudo-text controls.
- Boundary glyphs share measurable mutual information.
- Uncertain separators are physically narrower in independent image-coordinate measurements and may function as within-unit junctures.
- Neither Naibbe-like ciphertext nor self-citation controls reproduce all reported edge-coupling and vocabulary-richness signatures.

**Why it matters:** this directly affects our Naibbe attack, which must not assume EVA spaces are true plaintext word spaces. Reanalyse raw transliteration and image-coordinate evidence; distinguish confident and uncertain spaces; learn multi-glyph units and graded boundary probabilities. Reproduce the quire-level resampling and blind ink audit before treating the measurements as established.

## 3. Christophe Parisel (26 Mar 2026): directional/positional constraints
**Paper:** *Evidence of Layered Positional and Directional Constraints in the Voynich Manuscript*  
**Preprint:** https://arxiv.org/abs/2604.19762

The abstract reports an asymmetry between right-to-left optimisation within strings and left-to-right dependencies at token boundaries. Two tested generator classes (slot-based and Cardan-grille) did not reproduce all four signatures simultaneously.

**Why it matters:** creates a compact joint benchmark for candidate generators and ciphers. Retrieve versioned code/data, reproduce comparison languages and nulls, and add the four-signature test to our frozen evaluation battery. Do not equate directional statistical effects with actual reading direction.

## 4. Timm (21 Oct 2026): methodological review of Layfield–Davis
**Paper:** *The Singulion and the Sequence: A Methodological Review of Layfield and Davis on the Voynich Manuscript*  
**Landing page:** https://www.academia.edu/170072857/The_Singulion_and_the_Sequence_A_Methodological_Review_of_Layfield_and_Davis_on_the_Voynich_Manuscript

Timm accepts that elevated textual similarity within physical bifolia is real, but argues that the inference about intended reading order is not supported. He identifies potential confounding by Currier A/B language across conjoint versus facing pages, and missing permutation-null and shuffled-known-text calibration for similarity-based resequencing.

**Why it matters:** we must not adopt a reordered manuscript as fact. Reproduce both Layfield–Davis and Timm's critique, test language-stratified controls, permutation nulls and known-text shuffling. Treat physical bifolium similarity and proposed reading sequence as separate hypotheses.

## 5. Foundational controls still essential
### Gaskell & Bowern (2022)
**Paper:** *Gibberish after all? Voynichese is statistically similar to human-produced samples of meaningless text*  
- Paper: https://ceur-ws.org/Vol-3313/paper4.pdf
- Code/data: https://github.com/danielgaskell/voynich
- 42 human volunteers produced short meaningless texts. The authors report that some samples reproduce many Voynich-like statistics, while gibberish also differs on information content, repetitions, line/page placement, autocorrelation and average Zipf fit.
- Critical limitation: short samples cannot test whether higher-level page/quire structure can be generated this way.

Reproduce with sample-length-matched and writer-held-out controls; never use the classifier as a definitive semantic detector.

### Timm & Schinner (2020) and discussion (2023/2024)
- Generator: https://doi.org/10.1080/01611194.2019.1596999
- Additional materials: https://doi.org/10.5281/zenodo.2531632
- Discussion: https://doi.org/10.1080/01611194.2023.2225716
These provide the concrete self-citation generator and a discussion of text-creation hypotheses. Reproduce the exact generator, not a loose imitation.

## Updated priorities (supersede earlier ordering where relevant)
**P0 — Units and boundaries:** implement a boundary-aware transcription representation: high-confidence spaces, uncertain separators, no-space baseline, multi-glyph units, and image-coordinate widths. Do not equate tokens with words.

**P1 — Calibrated model bake-off:** reproduce Zhang–Sheng's matched-budget models and held-out statistics; include Naibbe, multi-key/nomenclator variants, Timm–Schinner copying, Gaskell–Bowern human gibberish, and language baselines.

**P2 — Directional signature benchmark:** reproduce Parisel's joint four-signature criteria and test every candidate generator/cipher on identical controls.

**P3 — Naibbe solver positive controls:** keep forward implementation audit separate from blind inversion. Improve solver on known plaintext with true deck, unknown deck, boundary noise and author-held-out tests. No Voynich attack until controls meet predeclared thresholds.

**P4 — Codicology:** reproduce Layfield–Davis and Timm's critique with permutation nulls, Currier-stratified controls and shuffled known texts before using any proposed order.

## Guardrails
- A preprint abstract is not enough: retrieve and hash full text, code, data, supplements and version.
- Distinguish reported results from independently reproduced results.
- Keep null/negative findings and all model failures.
- Do not use any disputed boundary, ordering or transcription as ground truth without a sensitivity analysis.
- Do not claim a winner from in-sample fit; use held-out texts/pages and equal model budgets.
