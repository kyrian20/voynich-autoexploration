# Latin morphology oracle — held-out Vitruvius control (2026-12-22)

**Status: completed reproducible literal-recovery control. No EXP number assigned** (the repository's EXP numbering is frozen). Category: literal recovery. This is a new-author replication of the frozen Tacitus oracle protocol, not a Naibbe or Voynich experiment.

## Execution and provenance

- Workflow: [Latin morphology oracle Vitruvius held-out](https://github.com/kyrian20/voynich-autoexploration/actions/runs/51150682051) — `completed / success`.
- Triggering commit: `b889b4e899ab5145e4f1edf79baca7d84dbc3db1`.
- Workflow path: `.github/workflows/latin-morph-oracle-vitruvius.yml`.
- Frozen model source: `research/2026-12-20-latin-morph-oracle/run.js`; the workflow makes a copy and changes only the report label from Tacitus to Vitruvius.
- Artifact: `latin-morph-oracle-vitruvius`, ID `17584084604`, SHA-256 `bd9eb2d4b74ad1eccce095f92dbd9b4291cb64267e3b4b4b11e5b713212dce0c`.
- Artifact files include `run.js`, `result.json`, byte-identical `rerun.json`, and `hashes.txt`. The two JSON runs were compared with `cmp`.

### Exact sources

PerseusDL `canonical-latinLit`, commit `ec4cd4eacc2fb15239e769bb45e8cc4770ee2412`, CC BY-SA 4.0.

- Training: Caesar, *De bello Gallico*, blob `8313007609bcfe2e37ddc1296ff958fc8e1f779f`; first 6,000 source lines supplied to the frozen oracle, 1,600 eligible paragraphs used for training and the next 60 disjoint paragraphs for development.
- Test: Vitruvius, *De Architectura*, blob `4e3a16d47a2e7913ac6388d13ee352be8aca4a12`; first 30 eligible paragraphs (10–80 words) held out from training and development.
- The Vitruvius TEI header identifies the author, work, 1912 Krohn edition and CC BY-SA 4.0 license.

SHA-256 (from the workflow artifact):
- transformed frozen runner: `afa2fe35ccad0722485296515b5e69f7c3880b83136b19cac88945a2c27e1e2a`
- result JSON: `89f0184eca260ca86c874107cff82b56bd691b9a1f4b61d23de84d4044dd3abb`
- Caesar input: `f3fe735c1579def8084982f4ff07b7428da67f4617c8811f08d98c6a33e2c7bd`
- Vitruvius input: `05dcb1b88a1be9ed81806babf96301cae06a601d855f52adfbf2e55a16bd1786`

## Frozen protocol

The model and hyperparameters are unchanged from the 20 December Tacitus oracle experiment. Six configurations are compared; context strength is selected only on Caesar's disjoint development passages. The selected model is the morphology/spelling unigram (`morph_u`, k=0), matched against spelling-only unigram (`spell_u`, k=0). Test passages are not used for model selection.

## Results

Test population: 30 Vitruvius paragraphs, 1,576 words, 9,849 letters; 616 test words are out of the Caesar training vocabulary.

| Model | Word edit error | Word-boundary F1 | Word-span F1 | Three-word-span F1 | Exact passages |
|---|---:|---:|---:|---:|---:|
| Lexicon baseline | 51.40% | 0.781 | 0.595 | 0.319 | 0/30 |
| Spaced character 4-gram | 36.29% | 0.871 | 0.711 | 0.468 | 1/30 |
| Matched spelling unigram | 31.47% | 0.889 | 0.749 | 0.524 | 1/30 |
| **Morphology/spelling unigram** | **23.86%** | **0.918** | **0.810** | **0.625** | **1/30** |

- Versus the spaced character 4-gram baseline, morphology reduces word edit error by **12.44 percentage points** and improves three-word-span F1 by **15.74 points**. Both predeclared gates pass.
- Versus the matched spelling-only unigram, morphology reduces word error by **7.61 points** and improves three-word-span F1 by **10.14 points**. This supports a contribution from the stem/ending proxy beyond simply adding open-vocabulary spelling.
- Exact fully recovered passages remain **1/30**, unchanged from both spaced character and matched spelling baselines. Thus the improvement is local segmentation/recovery, not a broad recovery of complete passages.

## Failure and correction

The first triggered run, [51150579939](https://github.com/kyrian20/voynich-autoexploration/actions/runs/51150579939), failed before the model ran because the workflow attempted to copy `caesar.xml` onto itself. The workflow was corrected by removing that redundant copy; the next run succeeded. No experiment result was counted from the failed attempt.

## Interpretation and limits

This is an oracle segmentation control: the letters are already correct. It is not a ciphertext decode, not an inverse-Naibbe test, and no Voynich folio was evaluated. The model is a statistical stem/ending proxy, not a validated Latin morphological analyser. The test is one author, one work, 30 paragraphs; paragraph-level passages are not independent authors. The exact-passage count did not improve. Do not interpret this result as evidence that Voynich is Latin.

## Next falsifiable step

Integrate the frozen morphology prior into the Naibbe joint lattice/beam without changing the model after opening the held-out test. First reproduce the existing Livy and Sallust controls with the same metrics; then test a fresh author only after freezing the integration and its thresholds. Report oracle segmentation separately from cipher recovery, and preserve the uniform, cryptographic and linguistic weighting baselines. No reserved Voynich folios until all predictions and source hashes are frozen.
