# Naibbe inverse pilot audit — 2026-12-24

Status: audit only; NOT a new EXP and NOT a new scientific run.

## Verified GitHub state
- Latest commit on the repository history returned by GitHub: 2081a2f7fecda74c02d96cfbd217c7cee195ee32 (2026-12-24T00:33:53Z), "Fix Naibbe pilot artifact name interpolation".
- Latest relevant workflow runs for that commit: Voynich Check 51474154431 and Naibbe pinned blind inverse Caesar to Virgil 51474154433; both completed successfully.
- Naibbe run job: pilot, 7/7 steps completed.
- Artifact: naibbe-blind-inverse-pilot-51474154433, artifact ID 17722636129, SHA-256 6e510c2ce03779422433050207d7d8b7bad36d02f94a122dae2784451e71438a.
- Workflow file: .github/workflows/naibbe-blind-inverse-pilot.yml; workflow_dispatch is present. The available GitHub connector in this run exposes GET/read and contents writes but no workflow_dispatch POST action. No new run was dispatched.

## Code-level correction to interpretation
Inspection of research/naibbe-blind-inverse-pilot.py shows decode_span(mode="uniform") gives every path zero incremental score and then selects max((score, plaintext)), i.e. lexicographic tie-breaking. It is NOT a uniform random decoder. Therefore the reported 0/180 exact-line score for "uniform" is invalid as a neutral baseline and must not be used in comparative inference. Preserve the historical output; do not overwrite it.

The crypto and language modes remain deterministic path-ranking baselines, not posterior sampling. The current pilot uses Caesar De Bello Gallico (up to 500 eligible lines) for training and Virgil Aeneid (up to 60 eligible lines) for test, seeds 19/2706/20261223, pinned Naibbe upstream commit 5145f526b52741a6dca14201147f687e62c7162e, 3% ciphertext-space deletion, and no inserted-space condition. Original plaintext word boundaries are not scored.

## Research interpretation
The repository's state/voynich_grammar_spec.md records C001: position-blind mechanisms, including Naibbe homophonic cipher, fail the joint positional grammar battery (max am_ll 1.1x versus VMS 6.811x; exp_170/171/172/173/176). This is compatible with Naibbe being useful as a reversible Latin/Italian benchmark, but not as a full Voynich generator. Do not treat successful Latin recovery as evidence that Naibbe explains Voynich.

Public literature checked 2026-12-24:
- Greshko, "The Naibbe cipher", Cryptologia, online 2025-11-26, DOI 10.1080/01611194.2025.2566408: https://doi.org/10.1080/01611194.2025.2566408
- Chunaev, arXiv:2612.21159, 2026-12-13: https://arxiv.org/abs/2612.21159
- Parisel, arXiv:2604.19762, 2026-03-26: https://arxiv.org/abs/2604.19762
- Yale Beinecke MS 408 description: https://beinecke.library.yale.edu/beinecke/collections/beinecke-cipher-voynich-manuscript

## Next falsifiable action
Create a separate versioned pilot (do not rewrite historical output): (1) neutral uniform path sampling with explicit seeded RNG and report variance/CI over independent seeds; (2) retain crypto and language Viterbi rankings; (3) add insertion-only, deletion-only, and combined space-noise conditions; (4) report character edit distance, glyph/token boundary F1, word-boundary F1, exact-word and exact-line recovery separately. Then test a genuinely new Latin author/work without tuning on Cicero, Caesar, or Virgil. Only after that, a separate Italian train/test by distinct works. Never evaluate Voynich reserved folios until predictions are frozen.

No experiment number assigned. This note records an audit and limitation, not an experiment.
