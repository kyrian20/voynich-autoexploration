# Literature intake: external Voynich research with actionable leads
**Date:** 2026-12-25  
**Status:** first structured intake; not a claim to have exhausted the entire literature.

## Executive summary
The most actionable external work currently identified:

1. **Carvalho (2026), 80 experiments:** controlled study. A short glyph-chain model plus local copying and page-level bias reproduces many statistics. Its Naibbe attack does NOT break its own known-plaintext control (best HMM/EM letter accuracy 23.8%, chance about 8%), so its negative Voynich result is explicitly inconclusive. Our best opening is a stronger faithful Naibbe solver.
2. **Greshko (2025), Naibbe:** historically plausible verbose homophonic substitution. We have pinned and audited the forward process; blind segmentation, deck-state inference and spaces remain unsolved.
3. **Layfield & Davis (2026), singulion structure:** argues bifolia may have been intended as four-page sequential units rather than nested quires; proposes reorderings. Testable codicological hypothesis, not a decoded reading.
4. **Bowern & Lindemann (2021), Yale topic-model data (2023):** linguistic baselines and an open dataset. Topic clusters reportedly align with a combination of scribal hand and illustration topic.
5. **Timm (2026):** proposes self-citation / iterative copying. Compare its predictions with Carvalho's copying model under common held-out tests.

## Source inventory and reuse conditions

### A. Jimmy Carvalho — Eighty experiments on the Voynich manuscript (September 2026)
- Site: https://jimmycarvalho.github.io/voynich-experiments/
- Code: https://github.com/JimmyCarvalho/voynich-experiments
- Archive: https://doi.org/10.5281/zenodo.22259446 (repository also cites version DOI 10.5281/zenodo.22259447)
- Reported coverage: experiments 1–80; Zandbergen–Landini EVA and Glen Claston v101; Latin, Portuguese, German, Hebrew, Greek, Turkish, Arabic, Finnish, Hungarian, Basque and Nahuatl controls; Naibbe controls.
- Repository states code MIT; site text and figures CC BY 4.0. Naibbe remains Greshko's work under its separate licence with citation requirement. Transcriptions/scans/corpora are fetched from their own sources.
- Reported findings: conditional glyph entropy around 2.12 bits; two-glyph memory; local near-copy signals; a model combining short glyph-chain habit, around 4% local copying and page-level preference bias matches several measurements. Labels behave differently from running text.
- Naibbe solver: segmentation recovers much of the control's token structure, but best listed HMM/EM attack reaches only 23.8% letter accuracy (chance about 8%). Since its own control is not solved, the paper explicitly leaves compatibility with the manuscript open.
- Reproduction entry points: exp65.py (memory length), exp66.py (order-k chain), exp67.py (chain + copying), exp73.py–exp75.py (page copying/bias/exclusive words), exp80.py–exp80e.py (Naibbe solver family).
- Our handling: treat each figure as a claim to reproduce; preserve negative controls; do not infer “meaningless text” from a generative model's fit alone.

### B. Michael A. Greshko — Naibbe cipher (Cryptologia, 2025)
- Paper: https://doi.org/10.1080/01611194.2025.2566408
- Code/data: https://github.com/greshko/naibbe-cipher
- Extended data: https://doi.org/10.5281/zenodo.16415087
- The paper says Latin and Italian encryptions reproduce several Voynich-like statistical properties while remaining manually executable with fifteenth-century materials.
- Code/dataset licence is modified MIT and requires citation of the original paper for publications using it.
- Our pinned source commit: 5145f526b52741a6dca14201147f687e62c7162e; context reference: aaf31b50f549b7f987a9c20e24f420c4656b7432.
- Extracted model details: 52-card deck weights alpha=20, beta1=8, beta2=8, beta3=8, gamma1=4, gamma2=4; RESPACING=17/36; UNAMBIGUOUS=true; reject/re-draw collisions; deck reshuffles on exhaustion. Normalisation must match source exactly (including W→UU, J→I, K→C and diacritic/ligature handling).

### C. Colin Layfield & Lisa Fagin Davis — Singulion Structure and the Voynich Manuscript (Digital Medievalist 19, 2026)
- Paper: https://journals.openedition.org/digitalmedievalist/2331
- Accessible PDF: https://ic.unicamp.br/~stolfi/voynich/docs/2026-layfield-davis-2331.pdf
- Text licence: CC BY 4.0; imported images may have separate terms.
- Argument: codicological and paleographic observations suggest bifolia were written/decorated before nesting; conjoint pages may be intended as consecutive four-page units. Their LSA comparison reports Voynich bifolium patterns unlike two comparison manuscripts and explores reorderings for selected quires.
- Authors qualify the proposed sequence as uncertain until the manuscript can be read; they acknowledge possible alternative explanations/chance.
- Audit targets: validate LSA preprocessing and stop-word selection; examine the small control-manuscript sample; account for page/bifolium dependence and multiple comparisons; test alternative similarity measures and permutation nulls; freeze reorderings before testing unseen folios. Never tune page order and decode on the same pages.

### D. Claire L. Bowern & Luke Lindemann — The Linguistics of the Voynich Manuscript (Annual Review of Linguistics 7, 2021)
- Paper: https://doi.org/10.1146/annurev-linguistics-011619-030613
- Useful survey of arguments and methods concerning phonological, morphological and orthographic structure; not a decipherment.

### E. Rachel Sterneck, Annie Polish & Claire Bowern — Topic modeling in the Voynich manuscript (Yale Dataverse, 2023)
- Dataset: https://doi.org/10.60600/YU/PXULND
- Version 1.0; dataset terms CC BY 4.0.
- Reports LDA, LSA and NMF page-topic clusters corresponding closely to a combination of scribal hand and illustrated subject matter.
- Action: retrieve/hash PDF and data; reproduce with hand/section controls and stratify validation by hand, section, bifolium and folio length.

### F. Torsten Timm — The challenge of analyzing a dynamic text (Cryptologia, online 7 Sep 2026)
- DOI: https://doi.org/10.1080/01611194.2026.2693462
- Proposes self-citation / iterative copying and vocabulary evolution as a dynamic generative account.
- Action: operationalise exact predictions and compare with Carvalho's copying model and our held-out line/page controls. A dynamic model must beat static alternatives out of sample.

## New verified result from our own repository (25 Dec 2026)
- Corrected Naibbe normalisation commit: dd29f6a0bf3cdaf75aa8e01a61c8967e6dc26d2e.
- Full-state forward/oracle audit run: https://github.com/kyrian20/voynich-autoexploration/actions/runs/51840081865
- Run success; job and all steps passed; artifact uploaded.
- Artifact SHA-256: 512872dc97f28acf4e483a71fd9b5448ad96735a3e976dcdcc5d8174a2898c94.
- result.json and rerun.json are byte-identical; hashes record SHA-256 of code, output, pinned tables and Tacitus source.
- On 30 Tacitus Agricola sections (5,886 plaintext letters), three seeds yielded 3,853–3,859 glyph tokens; the oracle recovered all 30 sections with exactly one candidate when supplied the true deck draws.
- Critical limitation: this is a full forward-state and table-inversion check with true deck draws supplied. It is not a blind attack, tests no Voynich folio, and does not infer spaces or deck state. Reusing the same 30 sections across seeds does not create independent texts.
- Therefore this validates implementation plumbing and a known-state upper bound only; it is not evidence that the Voynich is Naibbe.

## Prioritised next experiments

### P0 — Reproduce Carvalho's strongest Naibbe control and improve the solver
1. Fetch exact Carvalho revision, scripts, JSON outputs and fetch script; record commit and file hashes.
2. Reproduce exp80.py–exp80e.py on Greshko's exact known-plaintext control. First match the published 23.8% HMM/EM baseline within tolerance.
3. Improve in stages: (i) blind segmentation; (ii) joint deck/table-state inference; (iii) latent spaces with insertion/deletion noise; (iv) language-model decoding, comparing uniform and weighted scoring separately.
4. Use held-out Latin/Italian authors and works. Freeze parameters before holdout. Report letter accuracy, glyph-boundary F1, word-boundary F1, exact-word accuracy and plaintext likelihood separately.
5. Do not test Voynich until solver reaches a predeclared control threshold; true key is positive control, shuffled/random ciphertext negative control.

### P1 — Independent reproduction of Carvalho's text-generation account
- Reproduce experiments 65–76 with identical transcription slices and controls.
- Test second-order memory, word-boundary mutual information, line-break reset, local copying, page bias and page-exclusive vocabulary.
- Audit EVA segmentation, transcription choice, hand annotations and train/test reuse.
- Compare Markov, local-copying, page-bias, natural-language, Naibbe and Timm-style dynamic models on the same held-out folios.

### P2 — Codicological reordering as controlled latent variable
- Encode proposed singulion/bifolium structure and Layfield–Davis candidate orders.
- Reproduce LSA, then test alternative models and dependence-aware null distributions.
- Compare model/decoding scores under current and proposed orders with scoring rules frozen in advance.
- Reordering only counts if it improves held-out predictions or yields independently testable structure.

### P3 — Yale linguistic/topic baselines
- Obtain Yale Dataverse materials and Bowern/Lindemann comparison corpora; preserve licence metadata and hashes.
- Reproduce topic clustering with hand/section controls; use annotations to stratify validation, never leak labels into decipherment.

## Guardrails
- No decipherment claim without coherent continuous text, fixed key/rules, held-out folios and independent reproduction.
- Distinguish evidence, hypothesis and speculation in every report.
- Keep negative results and failed solver runs.
- Never silently change transcription, segmentation, normalisation, source revision or seeds.
- Do not use page order, labels, images or topic predictions as plaintext cribs unless explicitly predicted and evaluated on held-out data.
- Credit all source authors and preserve licences; do not mirror third-party datasets where terms prohibit it.

## References
- Carvalho, J. (2026), Eighty experiments on the Voynich manuscript, DOI 10.5281/zenodo.22259446 / version 22259447.
- Greshko, M. A. (2025), The Naibbe cipher, Cryptologia, DOI 10.1080/01611194.2025.2566408.
- Layfield, C. & Davis, L. F. (2026), Singulion Structure and the Voynich Manuscript, Digital Medievalist 19.
- Bowern, C. L. & Lindemann, L. (2021), The Linguistics of the Voynich Manuscript, Annual Review of Linguistics 7, DOI 10.1146/annurev-linguistics-011619-030613.
- Sterneck, R., Polish, A. & Bowern, C. (2023), Topic modeling in the Voynich manuscript, Yale Dataverse, DOI 10.60600/YU/PXULND.
- Timm, T. (2026), The challenge of analyzing a dynamic text, Cryptologia, DOI 10.1080/01611194.2026.2693462.
