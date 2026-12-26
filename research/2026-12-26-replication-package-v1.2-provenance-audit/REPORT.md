# Replication package provenance and licence audit (2026-12-26)

**Status:** source/provenance audit only. Not an experiment, not a reproduction, and not a decipherment.

## Current public record checked

1. The Voynich Studies publications page, updated 23 December 2026, identifies Paper I, *A Workshop Cipher*, as a Zenodo preprint and says the replication package was updated to v1.2 on 22 October 2026. Its chronology gives DOI `10.5281/zenodo.23552487` and says that version contains 431 files.
2. The separate Data & Code page advertises `voynich_replication_v1.2.zip` at 43.3 MB and describes 208 script/report files, normalized corpora, a labels dataset, registries and a smoke test. However, that page itself says it was updated 31 July 2026, so its 208-file count is stale or at least inconsistent with the later 431-file chronology.
3. The same Data & Code page says the authors' own corpora and scripts are shared for non-commercial research, while third-party sources retain their own licences and are linked rather than redistributed.
4. The publications page identifies the preprints as CC BY-NC-ND 4.0. This preprint licence must not be assumed to override the distinct terms of individual corpus sources or code dependencies.
5. The public Zenodo record/API for DOI `10.5281/zenodo.23552487` could not be opened by the available web retrieval in this audit. Therefore the exact archive filename, byte size, checksum, record version metadata and per-file licence manifest remain unverified here.

## Sources

- Publications (updated 23.12.2026): https://voynich.site/publications?lang=en
- Data & Code (page labels itself updated 31.07.2026): https://voynich.site/data-and-code?lang=en
- Paper I record: https://doi.org/10.5281/zenodo.23552487
- Earlier Paper I DOI listed on the publications page: https://doi.org/10.5281/zenodo.21761191

## Reconciliation

The later publications chronology is the better source for the claimed v1.2 revision date and 431-file count. The Data & Code page is useful for describing package contents and the stated non-commercial research restriction, but its displayed 208-file count conflicts with that later chronology. Do not silently merge the counts or claim a verified archive hash.

The package is a promising route to inspect the workshop-model generator, decoder and negative controls. It is not yet a directly reproducible dependency for this repository because the exact v1.2 archive and its complete licence/dependency manifest have not been independently retrieved and hashed.

## Consequences for our Naibbe programme

- Keep Greshko's implementation pinned independently at `5145f526b52741a6dca14201147f687e62c7162e`; contextual reference remains `aaf31b50f549b7f987a9c20e24f420c4656b7432`.
- Do not call the broad "Naibbe-class workshop model" byte-identical to that pinned implementation.
- Before importing or executing Averyanov's code, obtain the exact v1.2 archive, calculate SHA-256, inspect README and every licence/dependency notice, and isolate third-party corpora under their original terms.
- Then run a small Latin-only, new-author train/test pilot with identical parameter budgets for uniform, cryptographic-letter weighting and linguistic weighting. Report plaintext-letter recovery, glyph-boundary recovery and word-boundary recovery separately under controlled space insertion/deletion.
- Do not tune on Cicero. The historical Cicero figures in the 18 December checkpoint remain unverified against a specific commit until the original code and outputs are located.
- Freeze predictions before any physical-leaf holdout. No folio text is to be used as a tuning target.

## Reproducibility and limits

- No archive was downloaded in this audit; no package checksum is claimed.
- No code, corpus or frozen EXP was modified.
- No new numerical experiment was run.
- This is a provenance/licensing correction and does not count toward the 20-experiment block.
- No plaintext phrase or independently verified reading is established.
