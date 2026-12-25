# Static audit: purported blind Naibbe inverse (2026-12-25)

## Scope and provenance
- Reviewed master at commit `9fc2b4cee5646d925128da7ab6ea2edcfc6523a5`.
- Reviewed `.github/workflows/naibbe-blind-inverse-pilot.yml` (blob `d2695c094a191d2f39a39975322aeb7646f5293b`).
- Reviewed `research/naibbe-blind-inverse-pilot.py` (blob `b2bc5af28e93ffca1af32dda858465cce88d4c8f`).
- Pinned upstream encoder: `5145f526b52741a6dca14201147f687e62c7162e`.
- This is a static code audit, not a run and not a scientific experiment.

## Blocking findings

1. **The decoder still receives ciphertext token boundaries.** `decode(cipher, mode)` iterates over `cipher.split()`, then decodes each whitespace-delimited piece independently. Therefore the 3% space-deletion process does not produce a boundary-free line for the decoder; surviving spaces reveal segmentation. The workflow name and design description overstate blindness.
2. **Ambiguous reverse mappings are discarded.** The inverse catalogue is filtered by `len({x[0] for x in v}) == 1`. Glyphs with multiple plaintext readings are removed rather than preserved in a lattice. This biases coverage and cannot test ambiguity-preserving inversion.
3. **The cryptographic score is not a stateful deck likelihood.** It adds independent aggregate card-weight log probabilities per emission. It does not track the 78-card permutation, current deck index, sequential draws, or reshuffle transitions. This is not a full Naibbe v2 inverse.
4. **Only deletion noise is tested.** The design uses the upstream 3% respacing deletion rate; it does not independently test inserted spaces, deletion rates, or joint noise conditions.
5. **Plaintext word boundaries are unavailable and unscored.** The script explicitly concatenates per-token plaintext outputs and reports no word-boundary metric. This is a valid limitation, but the experiment cannot support word recovery.
6. **Training/test split is Caesar → Virgil, but corpus independence and licensing need a manifest.** The run should publish exact source editions, URLs, licenses, line selection rules, and hashes alongside results.

## Consequence
Any successful output from this script would be a partially boundary-informed, ambiguity-pruned, aggregate-prior reconstruction. It must not be described as blind line-level inversion or full stateful Naibbe recovery. Do not use it to assess Voynich compatibility.

## Required corrective design
- Concatenate the emitted glyph stream before decoding; pass no whitespace or token-boundary metadata to the decoder.
- Retain every upstream inverse alternative, including ambiguous unigram/bigram and compound mappings.
- Build a character-offset lattice; score complete paths while keeping truth boundaries in a scoring-only file inaccessible to the decoder.
- Compare (a) uniform complete-path sampling, (b) aggregate emission prior, and (c) a genuinely stateful deck-aware model that tracks deck permutation/index/reshuffles. Label (b) as an approximation.
- Use frozen Caesar-only training for the initial Latin pilot and a held-out author/work; then add independent insertion/deletion conditions. Report character edit distance/exact lines, glyph-boundary precision/recall/F1, and word-boundary/span metrics separately.
- Add tests proving that decoder inputs contain no whitespace, ambiguous glyphs remain in the lattice, and hidden boundary labels cannot affect decoding.
- Keep this audit separate from EXP numbering; do not overwrite frozen experiments.

## Status
No new Actions run was dispatched in this cycle: the connected GitHub integration exposes read operations and repository-content writes but no workflow-dispatch action. The existing latest run was checked separately. No experiment is counted here.
