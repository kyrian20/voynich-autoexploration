# 2026-12-29 run 52481922107: artifact and corpus audit

## Provenance
- Repository head at audit time: 06287bd47219daec5a3f7f88d5112670ade79ad2
- Workflow run: https://github.com/kyrian20/voynich-autoexploration/actions/runs/52481922107
- Run result: completed / success; job `check` completed all 249 steps.
- Main artifact: `residual-order-integrated-52481922107`
- Artifact id: 18126914359
- GitHub artifact digest: sha256:b4739c5bd9d4b4319929a2cf66405d5e46bfd905dc11d996e3bbf73e11dd9c4f
- Downloaded ZIP SHA-256 was not independently recomputed in this audit; GitHub's artifact digest is recorded as supplied.
- Integration receipt: REPRODUCED_INTEGRATED_NOT_SEMANTIC_VALIDATION.
- V1/V2 outputs reproduced; 4 canonical corpora reused; no raw corpus copies added.
- All listed scripts and tests exited 0. This verifies computational reproduction, not scientific validity.

## Corpus identity findings from the artifact
The run's `reference_identity_audit.json` reports:
- `data/reference_corpora/arabic/quran_arabic.txt`: actually English, *Drum-Taps* (#8801), SHA-256 8adc6237eda291ec5e35c0ca1574b9eac6641c387b7f6d5183b112bd766f88c4.
- `data/reference_corpora/english/kjv_bible.txt`: actually English, *The Book of Mormon* (#17), SHA-256 7fe73321d11257c172a578c4bf35c53ba1859a3b0cbf37cbcd207df2faa8ead6.
- `data/reference_corpora/latin/caesar_gallic_wars.txt`: English translation, not Latin, SHA-256 eaa456256c46507f872efd965335b370605e6d323ca89ef2012cb71b516183d7.
- `data/reference_corpora/latin/vulgate.txt`: English Douay-Rheims, not Latin, SHA-256 d63b1b81824e259b1cf92ba8a6e5cbbf783e2a83214cf2c3db2ecd1459165bfe.
- `data/reference_corpora/latin/cicero_caesar_latin.txt`: empty, SHA-256 e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855.
- `data/reference_corpora/latin/cicero_de_officiis_latin.txt`: bilingual Latin/English; requires filtering audit, SHA-256 3a33a076d3dda42673ec7ab0331ae7e58fc150e7e92751c0adf6d1db7297b670.
- Dante Italian and Caesar Latin files have no header contradiction, but the audit explicitly does NOT fully adjudicate provenance/licensing/IVTFF conformance.

The integrity checker reports 15 files checked, zero byte-integrity errors, and quarantines the empty Cicero file. Byte integrity must not be confused with language/provenance validation.

## Residual-order result scope
The calibrated output labels itself `EXPLORATORY_REPAIR_NOT_NEW_CONFIRMATION`; the uncalibrated output labels itself `EXPLORATORY_NO_SEMANTIC_ASSIGNMENTS`. Source commit embedded in both result JSON files: b566b6fa461f3a4e6fd8bb3a1aaa6e71f035f190. The six-source preparation uses 3,880 common IDs. The artifact is a reproduction/repair of the existing residual-order analysis, not a new independent experiment and not a Voynich decipherment.

## Interpretation and next action
1. Do not use the misidentified English files as Latin/Arabic controls.
2. Keep Cicero and bilingual *De Officiis* excluded until independently sourced, filtered, and hash-locked.
3. Adjudicate source editions and licenses for Caesar, Dante, Sallust, and the proposed Italian training text before any cross-work Naibbe pilot.
4. Next experimental task should be a small, single-language, cross-work Naibbe inverse pilot with three decoders (uniform, cryptographic weighting, linguistic weighting), fixed Naibbe revision 5145f526b52741a6dca14201147f687e62c7162e and contextual reference aaf31b50f549b7f987a9c20e24f420c4656b7432; explicitly report letters, glyph-boundaries, and word-boundaries.
5. Freeze all parameters and predictions before touching reserved Voynich folios. Never treat illustrations or a chosen transcription as known plaintext.

This file records an audit, not a completed experiment.
