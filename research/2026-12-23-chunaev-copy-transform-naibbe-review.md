# External study triage: Chunaev copy-transform mining — 2026-12-23

Status: literature integration only; not a local experiment and no EXP ID.

## Source and version
Petr Chunaev, "Unsupervised Copy-Transform Rule Mining for the Voynich Manuscript: Quantitative Comparison with Natural-Language Baselines", arXiv:2612.21159v1, submitted 2026-12-13.
- Abstract: https://arxiv.org/abs/2612.21159
- Full text: https://borowiecki.dev/pdf/2612.21159
- Version used: v1; later revisions must be diffed before reusing numerical claims.

## Findings relevant to our Naibbe programme
- The method scores exact and one-block edited copies of earlier nearby tokens against a character Markov background; training parameters/rule inventory are frozen before held-out scoring.
- In the 20-corpus comparison, edited-copy held-out weight was 34.7% (EVA) and 24.5% (v101), versus 1.5–8.9% in eleven natural-language texts. Word-internal edits carried 49.6% and 48.1%, versus at most 14.0% in those natural-language controls.
- Naibbe applied to Latin shares both broad patterns. This is a material caution: copy-transform signatures alone do not rule out a cipher.
- Across three surrogate models, 35–128 of 199 draws per model matched or exceeded the Voynich bigram score gain; none did so for unrestricted transcription or Timm's generator under the reported comparison.
- EVA and v101 are two transcriptions of the same manuscript, not independent witnesses. Their agreement is transcription-sensitivity evidence only.
- The reported association of dynamic copy-transform profile with scribal hand and illustration topic is an association, not proof of semantic content or decipherment.

## Consequences and falsifiable next test
1. Keep Naibbe as a live control for copy-transform signatures; do not infer language from those signatures.
2. Reproduce the paper's scoring code and corpus splits only after verifying public code/data versions and licences. The paper's method is not itself a verified implementation in this repository.
3. For our first pilot, freeze a Latin training work and a distinct held-out work. Generate Naibbe controls from the pinned upstream commit 5145f526b52741a6dca14201147f687e62c7162e with independent seeds.
4. Report exact-copy, edited-copy, internal-edit weight, source distance/half-life, and held-out log score separately. Compare uniform, cryptographic, and linguistic inverse solvers on known-plaintext ciphertext before any Voynich application.
5. Add line-position and vertical-dependence controls; do not shuffle across physical line/folio barriers. Preserve the F04 barrier/continuity corrections.
6. Do not evaluate reserved Voynich folios until predictions and all thresholds are frozen.

## Limitations
This is a preprint and numerical claims have not been independently reproduced here. Its own abstract reports that Naibbe shares the copy-transform patterns, so those patterns are not a discriminator against Naibbe by themselves. The surrogate comparison is conditional on the three specified surrogate families and their parameterization. No plaintext or phrase has been recovered from Voynich.

No local experiment was run in this cycle. No frozen EXP record was modified.
