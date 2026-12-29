# 2026-12-29 audit — Tacitus artifact correction and EXP-622/623 null replication

This is an audit/correction note, not a new experiment. No EXP number is assigned.

## Repository state checked first
- Latest commit before this note: a4458ab9001bcef488f0f96f9b713dd9dcc3338e.
- Latest Actions run before this note: Voynich Check #1998, run 52567910479, completed/success, on that commit.
- Latest scheduled research run: #118, run 52525576546, completed/success, source commit 47936fddfce0e90508441bbaa9ebf208908dd7d7.
- No run was active in the latest ten-run listing.
- The existing Naibbe Tacitus workflow and autonomous research workflow both declare workflow_dispatch. The connected GitHub toolset exposed GET/read and file-write actions but no workflow-dispatch action; no dispatch is claimed.

## Corrected reading of Naibbe Tacitus run #5
Artifact: https://github.com/kyrian20/voynich-autoexploration/actions/runs/52501794767
Artifact name: naibbe-tacitus-independent-space-noise; artifact id 18136936325.
- result.json and rerun.json are byte-identical.
- SHA-256 result.json: b51446c7827119e212dbcfe696f08e18605ce8b011916c785c2808579c3901ae.
- SHA-256 run.js: 6dafd31f65d4f92c6b96c3ae1e9b1f1cf9f9029917a463fab48e28fb2abe77c5.
- SHA-256 tables.csv: 4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec.
- SHA-256 training XML extracted: 09487e651b9d8407ca7677152d006b974c88080129c8f70c3ad1227ae316499e.
- SHA-256 test XML extracted: c6ed0dbc08ef63e3291468445fa3e489356b66faf3dfa9018ee5471228210676.
- Training: Vergil, Aeneid, 1,500 rows, 55,634 letters, 9,419 words.
- Test: Tacitus, Agricola, first 30 eligible sections, 30 rows, 5,886 letters, 944 words; 90 runs per strategy/condition.
- Crucial correction: this workflow explicitly describes a *simplified fixed-digraph transfer*, not the full Naibbe inverse. The prior conversational shorthand suggesting 89/90 exact lines and approximately 0.01% error is not supported by this artifact and must not be repeated.
- At zero space noise, letter error rates: uniform 0.006569; crypto-weighted 0.003851; language-weighted 0.000113; oracle 0. Word error rates remain 0.7122, 0.7066, 0.7009 and 0.7002 respectively; word-boundary F1 remains approximately 0.59–0.60 despite glyph-boundary F1=1.
- With 25% deletion + 25% insertion: crypto-weighted LER=0.045985, glyph-boundary F1=0.95945, word-boundary F1=0.40124, word-span F1=0.20938; language-weighted LER=0.006796, glyph-boundary F1=0.99253, word-boundary F1=0.59307, word-span F1=0.35517. Uniform is not reported for the noise grid by this workflow.
- Therefore the correct robust conclusion is narrow: language-weighting outperforms crypto-weighting in this simplified channel; word recovery remains poor. This is a synthetic control, not a full Naibbe inversion and not a Voynich folio test.

## Scheduled research artifact #118: EXP-622 / EXP-623
Artifact: https://github.com/kyrian20/voynich-autoexploration/actions/runs/52525576546
Artifact name scheduled-research-52525576546; artifact id 18145254657.
- EXP-622 ZL3b matched interaction: 5,162 ch/sh occurrences with two neighbors; 472 matched strata; 144 folios. Following contrast 4.38 pp; preceding contrast 3.85 pp; interaction +0.53 pp; two-sided permutation p=0.82342 (10,000 replicates).
- EXP-623 IT2a sensitivity replication: 5,374 occurrences; 485 matched strata; 149 folios. Following contrast 4.50 pp; preceding contrast 5.41 pp; interaction -0.91 pp; p=0.69003 (10,000 replicates).
- Neither result supports a greater post-digraph ch/sh vowel contrast than the preceding-character control. IT2a is an alternative transcription of the same manuscript, not independent replication.
- The simple parser strips annotation forms and tokenizes alphabetic strings; lexical-template confounding remains. The scripts and results are in the workflow at source commit 47936fddfce0e90508441bbaa9ebf208908dd7d7.
- The current research/EXPERIMENT_REGISTER.md still contains only older numbering/context (updated 2026-10-21) and does not reconcile EXP-622/623. Do not assign new EXP IDs until the historic master register is reconciled.

## External literature checked 2026-12-29
- Yale Beinecke's current page continues to state that the script is unidentified and the text undeciphered; cryptographic approaches have failed to decipher it if it is encoded: https://beinecke.library.yale.edu/beinecke/collections/beinecke-cipher-voynich-manuscript
- Chunaev, 13 Dec 2026, arXiv:2612.21159, reports that the Naibbe cipher of Latin shares copy-transform signatures, so those signatures are not uniquely diagnostic of a Voynich plaintext or of copying: https://arxiv.org/abs/2612.21159
- Kummervold, 10 Dec 2026, arXiv:2612.17262, proposes a two-dimensional layout-driven generative account. It is a competing preprint hypothesis, not a verified solution: https://arxiv.org/abs/2612.17262
- Layfield/Fagin Davis's proposed misbinding hypothesis is reported in Smithsonian on 22 Oct 2026; the underlying Digital Medievalist page was inaccessible to the web fetch due to its anti-bot challenge. Treat the binding hypothesis as a research lead, not settled fact: https://www.smithsonianmag.com/smart-news/this-mysterious-medieval-manuscript-has-stumped-scholars-for-well-over-a-century-could-its-pages-have-been-bound-out-of-order-this-whole-time-180989737/

## Next falsifiable action
Before another language pilot, reconcile the EXP register and correct all summaries of the Tacitus simplified-channel artifact. For a useful F04 continuation, use a physical-layout null matched by folio, scribe/hand, line position, line length, and adjacency; test whether the within-line length covariance survives these controls, and evaluate vertical adjacency separately. The new misbinding proposal should be treated as a possible confound on page-order-dependent tests, not as evidence for decipherment.
