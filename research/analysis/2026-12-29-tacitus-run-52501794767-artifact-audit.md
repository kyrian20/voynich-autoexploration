# Audit: fresh Tacitus Naibbe artifact (2026-12-29)

## Provenance
- Latest repository commit at audit start: `28e7df3b704bf3bd84aadcda4520b71595f090ff`.
- Latest Actions run at audit start: [52501855816](https://github.com/kyrian20/voynich-autoexploration/actions/runs/52501855816), success, auditing the preceding commit.
- Target calculation run: [52501794767](https://github.com/kyrian20/voynich-autoexploration/actions/runs/52501794767), workflow `naibbe-tacitus-independent-space-noise.yml`, success, head commit `edeb2baaa39b7fdf56d56a692afa6ff8079bdc46`.
- Artifact ID: `18136936325`; GitHub digest and locally verified ZIP SHA-256: `cb0ca02fd17063443b607e52e54155cb7d4a984d1f46bb2fe642e38861d3a8eb`.
- Extracted `result.json` SHA-256: `b51446c7827119e212dbcfe696f08e18605ce8b011916c785c2808579c3901ae`.
- Runner source SHA-256 in the artifact: `6dafd31f65d4f92c6b96c3ae1e9b1f1cf9f9029917a463fab48e28fb2abe77c5`.
- Artifact was downloaded and extracted locally; `result.json` and `rerun.json` are byte-identical (the workflow also ran `cmp`).

## Frozen corpus and versions
- Training: Vergil, *Aeneid*, 1,500 eligible rows, 55,634 letters, 9,419 words.
- Holdout: Tacitus, *Agricola*, first 30 eligible sections, 5,886 letters, 944 words.
- Seeds 19, 2706, 20261216 reuse those same 30 sections; 90 passage-runs are not 90 independent texts.
- Naibbe table source commit: `5145f526b52741a6dca14201147f687e62c7162e`; context reference: `aaf31b50f549b7f987a9c20e24f420c4656b7432`.
- Latin corpus commit: `ec4cd4eacc2fb15239e769bb45e8cc4770ee2412`; TEI headers declare CC BY-SA 4.0.
- Input hashes: table `4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec`; Aeneid `09487e651b9d8407ca7677152d006b974c88080129c8f70c3ad1227ae316499e`; Tacitus `c6ed0dbc08ef63e3291468445fa3e489356b66faf3dfa9018ee5471228210676`.

## Results recovered from the current run artifact
All conditions aggregate 90 passage-runs. Letter error / word error are percentages; F1 values are unit scale.

| Condition | Decoder | Letter error | Word error | Glyph-boundary F1 | Word-boundary F1 | Word-span F1 | Exact letter strings |
|---|---|---:|---:|---:|---:|---:|---:|
| no noise | uniform | 0.657 | 71.22 | 1.000 | 0.591 | 0.356 | 48/90 |
| no noise | probability weighted | 0.385 | 70.66 | 1.000 | 0.597 | 0.360 | 59/90 |
| no noise | Aeneid-trained language prior | 0.011 | 70.09 | 1.000 | 0.600 | 0.364 | 89/90 |
| no noise | letter oracle | 0.000 | 70.02 | 1.000 | 0.600 | 0.365 | 90/90 |
| 10% deletion | weighted | 0.906 | 71.43 | 0.995 | 0.594 | 0.353 | 43/90 |
| 10% deletion | linguistic | 0.079 | 70.23 | 0.999 | 0.599 | 0.363 | 82/90 |
| 10% insertion | weighted | 2.090 | 71.43 | 0.990 | 0.451 | 0.247 | 18/90 |
| 10% insertion | linguistic | 0.164 | 70.13 | 0.999 | 0.594 | 0.361 | 77/90 |
| 25% deletion | weighted | 1.693 | 72.07 | 0.986 | 0.588 | 0.346 | 25/90 |
| 25% deletion | linguistic | 0.261 | 70.52 | 0.997 | 0.596 | 0.360 | 69/90 |
| 25% insertion | weighted | 2.294 | 71.89 | 0.984 | 0.485 | 0.273 | 9/90 |
| 25% insertion | linguistic | 0.249 | 70.13 | 0.997 | 0.598 | 0.363 | 72/90 |
| 25% deletion + 25% insertion | weighted | 4.598 | 74.26 | 0.959 | 0.401 | 0.209 | 2/90 |
| 25% deletion + 25% insertion | linguistic | 0.680 | 70.76 | 0.993 | 0.593 | 0.355 | 45/90 |

Exact fully spaced word recovery was 0/90 for every decoder, including the letter oracle. The oracle's word error remained 70.02%, so this implementation's segmentation/offset evaluation is a severe bottleneck and must be fixed before drawing conclusions about word recovery.

## Interpretation and limits
1. The Aeneid-trained character-transition prior transfers strongly to Tacitus **for letters in this simplified channel**. At zero noise it produced 89/90 exact letter strings; under 25% deletion plus 25% insertion it produced 45/90.
2. It does not recover the word sequence: exact words are 0/90 and word error remains about 70% even with oracle-perfect letters. Do not present letter recovery as phrase recovery.
3. Insertions damage the weighted decoder more than deletions in this setup; the language prior is more robust. This is conditional on the decoder being told the true noise rates and fixed digraph rule.
4. This is a simplified fixed-digraph Naibbe-derived channel, **not the full published Naibbe state machine**; it is not a Voynich test and no Voynich folio was evaluated.
5. The 90 runs reuse 30 sections and three seeds; they are repeated stochastic trials, not independent source texts.
6. Do not expand this toy grid. Next falsifiable step: audit/fix the oracle word-segmentation metric with an independent, preregistered Latin/Italian corpus split, then implement the full pinned Naibbe forward/inverse before any reserved-folio evaluation.

No new EXP number is assigned; this is an audit of an existing completed diagnostic, not a new experiment.
