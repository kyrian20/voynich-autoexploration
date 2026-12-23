# External benchmark update: Parisel four-signature test of Naibbe — 2026-12-23

Status: external result triaged and mapped to the local Naibbe work. This is **not** a locally reproduced experiment and receives no EXP ID.

## Source and provenance
- Christophe Parisel, “Evidence of Layered Positional and Directional Constraints in the Voynich Manuscript: Implications for Cipher-Like Structure”, arXiv:2604.19762v1, dated 2026-03-26 in the arXiv stamp / 2026-04-23 in the manuscript.
- Public full text: https://arxiv.org/abs/2604.19762
- DOI: https://doi.org/10.48550/arXiv.2604.19762
- ResearchGate copy declares CC BY 4.0; prefer the arXiv version and verify its license metadata before redistributing source/data.
- The paper says its Voynich corpus is RF1b-e EVA, 37,016 words / 5,820 sentences. Comparison set: Moby Dick (English), Le Comte de Monte Cristo (French), Hebrew Wikipedia, Arabic Big Corpus. The author explicitly calls this a convenience sample, not a typologically representative language sample.

## Frozen joint criterion reported by the paper
A generator must meet all four simultaneously:
1. E→S boundary transition: 70–95%.
2. Bilateral positional extremity: present in >50% of runs.
3. Cross-boundary mutual information: >0.10 bits.
4. Zipfian boundary distribution: power-law fit R² >0.85 and coefficient of variation >0.8.

The manuscript reportedly meets 4/4. These are paper-specific thresholds, not universal linguistic laws.

## Naibbe result reported
Parisel reports a faithful Naibbe encoder including UNAMBIGUOUS mode, tested for 20 independent runs on Pliny the Elder, *Naturalis Historia* books 16–17 (Latin), and Moby-Dick (English), approximately 37,000 output tokens per run.

- Pliny: E→S 48.7%; MI 0.040 bits; bilateral extremity 100%; boundary shape Intermediate; joint 1/4.
- Moby-Dick: E→S 52.6%; MI 0.053 bits; bilateral extremity 100%; boundary shape Intermediate; joint 1/4.

The reported failure is on E→S, MI and Zipfian shape. The paper attributes low E→S partly to unigram outputs overlapping prefix/suffix boundary graphemes, and low MI to independent card draws between successive cipher words. The author explicitly notes that Naibbe was not designed for these four metrics; this constrains the published architecture but does not disprove every cipher hypothesis.

## Implication for this repository
This is a high-value independent falsification target for our pinned implementation:
- Reproduce the four metrics on local Naibbe v2, using the pinned upstream commit 5145f526b52741a6dca14201147f687e62c7162e.
- First establish parity against upstream reference outputs; do not infer parity from import/configuration smoke tests.
- Match Parisel's EVA tokenization and UNAMBIGUOUS mode before comparing numbers.
- Separate source-language effects (Pliny vs another held-out Latin author; then Italian) from channel effects.
- Preserve the 20-run design and publish per-seed metrics, confidence intervals, corpus hashes and tokenization manifest.
- Add position-matched controls and shuffled word-order controls for cross-boundary MI.
- Do not tune against Voynich values and then call the same Voynich corpus held out.

## Caveats
- This is a preprint (not peer-reviewed according to the host page at retrieval); independently reproduce its pipeline before treating numerical claims as established.
- Only four comparison languages were used; no broad claim about all natural languages follows.
- The paper's own text notes transcription and segmentation dependence.
- No plaintext phrase was recovered from the Voynich manuscript. This is a benchmark of structural compatibility, not decipherment.

## Current local pipeline status
The latest repository commit at review time is 3a143ea11a74d9f51c20fb35a354ea338f79e536. The Naibbe pinned-source smoke run 51209567948 completed successfully, but it checks import/configuration/table loading and hashes only. It does not test forward-channel parity, inverse recovery, or the four-signature profile.

Next actionable task: build a dedicated, dispatchable benchmark workflow with pinned inputs and scripts for (a) upstream parity fixtures and (b) the four-signature metrics. Do not count this source audit or workflow preparation as an experiment.


## Erratum — 2026-12-23 05:31 UTC

A current review of the full arXiv text and the 2026-12-09 Popular Mechanics report requires narrowing the Naibbe claim above.

- Parisel arXiv:2604.19762v1 (https://arxiv.org/abs/2604.19762) tests a slot-based generator and a Cardan-grille generator. Its Methods/Results do **not** report a Naibbe run or a Naibbe score under the later dialect-specific adaptive criterion.
- Popular Mechanics (Shawn Gorman, published 2026-12-09; https://www.popularmechanics.com/science/a74580502/voynich-manuscript-code/) says an earlier version of Parisel's four-signature test gave Naibbe 1/4, but Parisel later recalibrated the test separately for Currier A/B and removed the Naibbe result. Therefore the 1/4 figures and Pliny/Melville numerical values in the section above are historical/preliminary reporting only; they are **not a current score under the paper's final adaptive rules** and must not be used as a pass/fail result for this repository.
- The current paper's dialect-specific references differ: Currier A E→S 71.0%, MI 0.5856, Zipfian R² 0.863/CV 1.45; Currier B E→S 64.3%, MI 0.4980, Intermediate R² 0.805/CV 1.53. A generator must be compared separately with each dialect, not with one global fixed threshold.
- The paper also clarifies that the RTL/LTR directional dissociation can be reproduced by a word-level Markov simulation and is not an independent diagnostic. The stronger targets are the joint positional signatures and their dialect-specific calibration.

Operational consequence: do not claim Parisel independently falsified Naibbe under the final criterion. Reproduce the final A/B metrics locally, then run pinned Naibbe against both references with exact EVA longest-match tokenization and publish per-seed outputs. Keep the older 1/4 report as historical context, not as the current benchmark result. No EXP ID is assigned to this literature correction.
