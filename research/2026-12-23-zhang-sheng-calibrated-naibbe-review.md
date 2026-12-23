# External study triage: calibrated model comparison and Naibbe — 2026-12-23

Status: literature integration only; not a local experiment and no EXP ID.

## Source
Xin Zhang and Victor S. Sheng, “Does the Voynich Manuscript Mean Anything? Calibrated Tests Find Little Trace of Language”, arXiv:2610.34499.
Full text: https://borowiecki.dev/pdf/2610.34499
The authors compare generative copying processes and cipher families under matched fitting budgets, using held-out statistics and decipherment solvers calibrated on known-plaintext controls.

## Directly relevant findings
- Their Cipher-N uses Naibbe tables to encode plaintext letters/letter pairs, while adding a copying scribe to make local repetition comparable with copying generators.
- In Table 3, Cipher-N has good in-fit distance (best 0.36/0.37; median 0.41/0.42) but poor held-out predictive checks: only 6/4 of 15 held-out statistics fall inside the predictive range, with predictive p=0.01/0.01. This is a useful warning against selecting a model by fit statistics alone.
- Copy-T also fails held-out checks (9/10 of 15; p=0.01/0.01).
- Cipher-C (word-class sequence encoding) performs better on the 15 held-out statistics (15/15 in one search and 15/15 in the other; p=0.32/0.59), but fails the combined 37-statistic check (p=0.01/0.02). It is not a decipherment.
- Cipher-W2 and Cipher-M2 illustrate that adding a second key can improve some held-out properties, but their all-statistic checks remain poor (p=0.01/0.01).
- The authors report no readable plaintext from the manuscript under their calibrated letter-cipher, word-code, and multi-code solvers where controls are readable. They retain a nomenclator with a second key and more than half of words miscopied as not excluded in 9/16 languages.
- Their word-pair line-sharing statistic is about half the strength of the weakest of 28 natural-language texts in 16 languages. This constrains ordinary plaintext models but does not exclude every cipher construction.

## Consequences for this repository
1. Do not equate Naibbe's in-sample/statistical resemblance with held-out explanatory success.
2. Our next Naibbe pilot must reserve whole works for testing and report fit and held-out statistics separately.
3. Include a copying/noise channel as a separately parameterized factor, not as an undocumented post-hoc adjustment.
4. Benchmark inverse solvers on encrypted controls with known plaintext before applying them to any reserved Voynich folio.
5. Keep word-class and nomenclator alternatives as competing falsifiable models; do not jump from their better fit to semantic claims.
6. Do not tune against the held-out statistics, and freeze predictions before folio evaluation.

## Limitations
This is a preprint and its numerical conclusions require independent reproduction. Its results concern specified model families, corpora, parameter budgets, and solvers; they do not prove that the manuscript is meaningless or that no cipher is possible. No phrase has been recovered from Voynich.

No local experiment was run in this cycle. This note does not modify frozen EXP records.
