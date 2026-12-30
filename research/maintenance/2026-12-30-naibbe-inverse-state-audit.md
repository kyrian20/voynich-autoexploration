# Static audit: Naibbe inverse pilot state and ambiguity

Date: 2026-12-30
Status: CODE AUDIT ONLY — no experiment executed; no EXP ID assigned.
Base: `46b6be04284c0f936a80e7b525611619bd5ce85a`
Branch: `audit/naibbe-inverse-state-and-ambiguity-20261230`

## Files and immutable source identities inspected

- `research/naibbe-blind-inverse-pilot.py`, blob SHA `02548af64ec9fbf9f5934a2efab6b20eb2eb8ec5`.
- `research/naibbe_decode_line.py`, blob SHA `7b19a720ab4d1f63eb114d989ab2ac097f5f3c14`.
- `research/naibbe_uniform_paths.py`, blob SHA `96067051a5628d52a3d17cc3ca0ebadbe49ac636`.
- `research/vendor/naibbe-v2-5145f526.py`, blob SHA `b566ad82e4b6ff0782ecdddebf77718dac44f292`.
- `data/reference_corpora/README.md`, blob SHA `bc4255d6bea77ca9e749ff51c9b420131fce8c1d`.

The vendored Naibbe code identifies Greshko (2025), DOI 10.1080/01611194.2025.2566408, and includes its reuse notice. The pilot fixes upstream commit `5145f526b52741a6dca14201147f687e62c7162e`; contextual reference remains `aaf31b50f549b7f987a9c20e24f420c4656b7432`.

## Findings

1. **Ambiguous readings are removed before decoding.** The pilot builds inverse entries for unigram and bigram emissions, then applies:
   `inv={g:v for g,v in inv.items() if len({x[0] for x in v})==1}`.
   It also admits a bigram only when `len(pairs)==1`. This intentionally excludes emissions with multiple plaintext readings. Consequently the solver does not invert the full published emission relation; it solves a pruned, easier subproblem. Coverage and error rates are conditional on this pruning.

2. **The "uniform" arm is uniform only over surviving segmentation paths.** `sample_uniform_path` samples complete paths with equal path probability, but its inverse map has already discarded ambiguous emissions. It is not uniform over all valid Naibbe plaintext/state paths.

3. **The cryptographic arm is a marginal approximation, not the exact deck process.** It uses per-table marginal weights and a two-card without-replacement correction for bigrams. The DP does not track the ordered shuffled deck, current deck index, deck exhaustion/reset, or the latent unigram/bigram respacing choices jointly across the line. It therefore cannot be described as exact Naibbe state inference.

4. **The language arm is Viterbi-style maximization.** It keeps the best score per final two-character context. It does not sum probability over latent paths, and its trigram model is trained on Caesar then evaluated on Virgil. This is a useful ranking heuristic, not a normalized marginal likelihood for comparing mechanisms.

5. **Spacing and metrics are incomplete.** `decode_line` removes all surviving ciphertext spaces. The generator deletes 3% of emitted token separators but does not insert separators. The report explicitly omits plaintext word-boundary recovery. It reports letter edit rate and exact-line recovery, not separate glyph-boundary and word-boundary scores.

6. **Corpus adjudication is incomplete.** The corpus manifest identifies Caesar as Latin, but describes the Virgil file only by a Latin language header and says its full adjudication is incomplete. The raw Gutenberg text includes edition/license boilerplate; the pilot's line filter and first-N selection should be frozen with a body-only extraction manifest before a confirmatory author-held-out test.

## External technical cross-check

A public Naibbe inversion review independently describes the need to retain all token candidates, all split points, merged-token segmentations, and a no-parse state; it also notes that the published display decoder hides readings and that Naibbe's latent deck state and respacing are not identified from VMS tokens alone. This is a methodological cross-check, not an independently reproduced result:
https://github.com/johnpippett/voynich/blob/main/docs/research/naibbe-inversion.md

The review's VMS token coverage is explicitly a VMS-fitted compatibility check because the published table strings were populated from common Voynich B affixes. It is not evidence that the manuscript used Naibbe.

## Required redesign before the next Naibbe experiment

- Keep every candidate emission and every split point, including ambiguous unigram/bigram collisions and a no-parse option.
- Separate a fast approximate decoder from an exact/validated latent-state solver. Do not label marginal table weights as exact deck inference.
- Model the shuffled deck and reset policy explicitly, or report a controlled approximation with a calibration test against known generated plaintext.
- Use explicit insertion and deletion noise, and score letters, glyph boundaries, and plaintext word boundaries separately.
- Strip front/back matter and freeze body-only source extraction, line selection, hashes, and licensing/attribution before training/testing.
- Train on Caesar only; evaluate a different author and work. No Cicero tuning. Freeze predictions and code before scoring held-out data.

## Decision

The existing pilot is a valid small synthetic stress test of a **pruned inverse heuristic**, not a full Naibbe inversion. Its limitations are material to interpreting its scores. Preserve the old script and results unchanged. Implement the redesigned solver in a new path and validate it first on known synthetic Naibbe ciphertext before any Voynich application.

No experiment was run in this audit. No EXP number assigned. No master files or frozen experiments modified.
