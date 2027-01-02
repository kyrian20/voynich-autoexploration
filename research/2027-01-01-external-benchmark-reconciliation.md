# External benchmark reconciliation: Parisel, Chunaev, Kummervold
Date: 2027-01-01
Status: literature/source audit and preregistration amendment; no manuscript experiment executed.
Branch: research/naibbe-inverse-exact-likelihood-20270101
Parent at authoring: 74520ca4234ad95fcab4f5b64bea4138c0009f2a

## Why this amendment exists
Recent public papers provide overlapping diagnostics. They must be reconciled before any new EXP is assigned. This note changes no frozen experiment, corpus, or holdout.

## Parisel arXiv:2604.19762 (v2)
Source: https://arxiv.org/abs/2604.19762
The paper's four-signature joint criterion is dialect-specific and comprises:
1. end-class to start-class boundary concentration (E->S);
2. bilateral positional extremity (start- and end-preferring grapheme classes);
3. cross-boundary mutual information;
4. boundary-distribution shape (Zipfian/intermediate/non-plateau).

The reported reference calibration differs between Currier A and B. Published values include E->S 71.0% (A) and 64.3% (B), cross-boundary MI 0.5856 (A) and 0.4980 (B), and distinct shape labels. Thresholds must be taken from the exact paper version and its tables, not copied from another draft or pooled across dialects.

Important negative result: the paper's RTL-vs-LTR directional dissociation is reproducible by a word-level Markov simulation sampling real Voynich words and transition statistics; it is therefore not an independent diagnostic of a cipher or language mechanism. The paper explicitly limits its four-language baseline and says the four signatures do not distinguish natural language, gibberish, and ciphertext by themselves.

Naibbe status: the current public reporting says Naibbe passed one of four in an earlier version of the test, but Parisel's later Currier A/B recalibration does not provide a current Naibbe score. Do not report a four-signature pass/fail for Naibbe until we recompute all four against the exact v2 dialect-specific thresholds on fresh, line-reset-faithful outputs.

## Chunaev arXiv:2612.21159
Source: https://arxiv.org/abs/2612.21159
The paper compares exact/edited copy-transform responsibility with character-Markov backgrounds, using EVA and v101 as two encodings of the same physical text. They are sensitivity analyses, not independent samples. The author explicitly reports that Naibbe shares the edited-copy patterns. Therefore copy-transform evidence alone is not a discriminator between Voynich and Naibbe.

The scoring objective is an explanation score conditioned on observed targets, not a normalized next-token probability. Rule mining and fitting must be frozen within training segments; no mined rule inventory or window may cross train/test segments. A competitive replication must report exact-copy and edited-copy separately and add the preregistered spatial clustering and line-edge diagnostics on held-out physical leaves. Compare natural-language controls, pinned Naibbe, and Voynich under identical tokenization and segment boundaries.

## Kummervold arXiv:2612.17262 v2
Source: https://arxiv.org/abs/2612.17262
Publicly accessible materials located in this audit: the arXiv paper record and supplementary-information PDF. The SI describes 79 open pages, 27 validation pages, and 22 blind pages in its analyses, plus XML word-box alignments and scans for selected image-based measurements. The author's separate 125-page unopened reserve remains unavailable to this project and must not be accessed or represented as replicated.

Bundle/data licence status: no separately licensed code/data bundle or repository was identified in the inspected arXiv record and public paper/SI material. The public availability of the PDF/SI does not grant reuse rights for third-party scans, XML alignments, or an unpublished bundle. Before importing any author's alignment or code, obtain an explicit source URL, version, licence, and file hashes. Until then, our independent analysis must use sources with clear reuse terms and document its own alignment procedure.

The headline claims (11 functional classes, 24-link planar graph, layout-driven slot overwriting, line-break memory reset) are hypotheses to test, not accepted facts. The reported controls include medieval Latin and positional-allograph controls; our replication must match layout, scribal hand, Currier, length, line position, and ink density. Holdout is by complete physical leaf/bifolium as appropriate, not page-side pseudoreplication. Never claim access to the 125 sealed pages.

## Naibbe forward lifecycle correction (important)
Pinned forward source: greshko/naibbe-cipher@5145f526b52741a6dca14201147f687e62c7162e; context aaf31b50f549b7f987a9c20e24f420c4656b7432.

The faithful published CLI call boundary is per nonempty input line:
- the CLI loops over input lines and calls encrypt_naibbe(cleaned_line, ...) separately;
- each function call initializes a fresh shuffled deck;
- deck recycling occurs only when that line's deck is exhausted;
- plaintext spaces are removed and respacing is applied separately to each nonempty line;
- blank/empty cleaned lines bypass the cipher.

A continuous whole-document call is a separately labelled ablation, not the pinned CLI workflow. Preserve this distinction in all long-range controls. The original plaintext spaces are not recoverable; score letters, emitted glyph tokens, inferred plaintext chunking, and original spaces separately.

## Frozen next tests
1. Parisel: reproduce all four signatures for Currier A and B independently; freeze calibration from the exact v2 paper; score Latin, pinned per-line Naibbe, and alternative generators with no retuning on held-out Voynich leaves.
2. Chunaev: train rule inventory on one set of complete leaves and score other leaves; do not treat EVA/v101 as independent. Report normalized probability diagnostics separately from the paper's explanation score. Add spatial clustering and line-edge metrics.
3. Kummervold: first verify the licensing/provenance of each XML/image source. Build independent word-box alignments where needed; preregister margin/headroom/wrapping/alternation/illustration-outline measures. Use matched Latin and Naibbe controls and holdout by physical leaf. No sealed pages.
4. Naibbe inverse: integrate exact respacing prior and toy transition DP only after production 78-card tests cover all six class counts, retries up to 10,000, fallback on the final rejected pair, between-draw deck exhaustion, and per-nonempty-line reset.

## Current limitations
This note is an external-method audit only. It adds no new Voynich token measurements, no decipherment, and no CI claim. The latest toy CI validates only its toy finite-deck oracle and respacing normalization, not production 78-card inversion.
