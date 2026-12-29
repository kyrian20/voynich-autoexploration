# External model audit — Averyanov Naibbe-class workshop hypothesis

Date: 2026-12-29
Status: external-literature audit and replication lead only; **not an experiment**, not an accepted mechanism, and not a decipherment.

## Primary public source checked this cycle

Voynich Studies, project page updated 2026-12-28:
https://voynich.site/?lang=en

Publications page, updated 2026-12-28:
https://voynich.site/publications?lang=en

Data and code page:
https://voynich.site/data-and-code?lang=en

Paper I: V. Averyanov (2026), *A Workshop Cipher: A Generative Model Reproducing the Statics and Dynamics of the Voynich Manuscript Text*, Zenodo DOI 10.5281/zenodo.21761191. The publications page says submitted to *Cryptologia* on 2026-08-22 and under review; it remains a preprint in the material inspected here. Paper II is a separate Zenodo preprint. The project states its own scripts/corpora are shared for non-commercial research; third-party sources retain their own licences. Do not copy the 43.3 MB package or redistribute source corpora until each licence is checked.

## What the author claims — and what remains unresolved

The project page now claims high confidence that the *writing procedure* is a verbose-table mechanism in the Naibbe class combined with workshop scribal habits (serial reuse, sandhi, anti-repetition and section-level table dialects). It explicitly does **not** claim a plaintext or any word reading.

Important internal qualifications on the same page:
- Test #406: none of 122 reported measures distinguished Latin passed through the model from a letter-level Markov text.
- Test #323: the rule-based quimqu gibberish generator described held-out pages better than the author's model.
- Tests #412 and #415–#418: even with the true key, the decoder reportedly recovered 81% of letters (94% in an earlier model); line-edge processing destroys information rather than merely concealing it.
- The model page lists unresolved defects, including soft-space behaviour and the manuscript's line-entry sequence; the latter was reported absent from 15 alternative mechanisms.
- A model that matches many marginal statistics is not thereby a plaintext-bearing cipher. The author explicitly separates mechanism from reading.

These are the author's own reported results, not independently replicated by this repository. Paper I is described as under review, not as an accepted peer-reviewed result. Treat the Naibbe-class claim as a strong, falsifiable external hypothesis, not a fact.

## Consequence for our Naibbe programme

Keep the requested inverse pilot (pinned Naibbe source commit 5145f526b52741a6dca14201147f687e62c7162e; contextual reference aaf31b50f549b7f987a9c20e24f420c4656b7432) separate from the external workshop-generator model. A successful inverse on synthetic Naibbe does not identify the Voynich mechanism.

The next useful replication is not another isolated statistic. It is a shared-configuration, held-out comparison of:
1. natural Latin from independent works;
2. natural Italian from independent works;
3. Naibbe ciphertext generated from those exact source works;
4. the external workshop model, only after its code/data licence and exact version are verified;
5. the manuscript transcriptions, with folio-level holdout frozen before scoring.

Freeze one common feature set and all thresholds before running the held-out comparison. Report both successes and defects. Include the line-entry sequence, soft-space/boundary behaviour, long-range burstiness, within-line composition, and vertical/folio structure. Use identical token caps and prevent windows crossing physical folio/paragraph boundaries unless explicitly modelled. Do not tune against reserved folios.

## Immediate access/licence gate

The project data page advertises a 43.3 MB replication archive with 208 script/report files and normalized corpora. It states project-owned corpora/scripts are for non-commercial research and third-party material is linked under its own licences. Before reuse, record the exact Zenodo version, archive SHA-256, per-file provenance and licence; if the licence does not permit the intended use, implement an independent reproduction from permitted public sources instead.

## Classification

- Evidence type: author-maintained research website and linked Zenodo preprint.
- Reproduced by this repository this cycle: no.
- Experiment count increment: **0**.
- No Voynich plaintext recovered or claimed.
