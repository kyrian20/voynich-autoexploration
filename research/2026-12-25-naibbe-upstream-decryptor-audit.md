# Naibbe upstream decryptor audit (2026-12-25)

## Verified source

- Repository: https://github.com/greshko/naibbe-cipher
- Pinned source commit: `5145f526b52741a6dca14201147f687e62c7162e`
- File: `decrypt_naibbe.py`
- Table source: `references/naibbe_tables.csv`; pinned blob recorded in the existing Tacitus control.
- License: modified MIT; preserve copyright/permission notice and cite Greshko (2025), Cryptologia, DOI 10.1080/01611194.2025.2566408.
- Context reference retained: `aaf31b50f549b7f987a9c20e24f420c4656b7432`.

## What the upstream decryptor actually does

The pinned `decrypt_naibbe.py` builds reverse unigram, prefix and suffix maps from the glyph table. For each already-delimited ciphertext token it:
1. checks for a unigram mapping;
2. enumerates every prefix/suffix split and keeps all distinct bigram readings;
3. in BASIC mode prefers a unigram when present;
4. optionally attempts a two-token compound split when a token is not directly decodable.

It does **not** infer missing token boundaries across a concatenated line. It does not use a language model, rank full-line paths, reconstruct the deck permutation, or recover the original plaintext spaces. Deck state affects forward token probabilities, but token-level reverse mapping is separate once the emitted token boundaries are known.

## Reconciliation with the 2026-12-24 Tacitus control

The successful run `51679411311` is a simplified fixed-digraph toy channel, not the pinned upstream encoder/decryptor. It correctly tests transfer of an Aeneid-trained character prior to Tacitus and controlled inter-glyph space insertion/deletion under that toy channel. It does not validate full Naibbe inversion.

Verified artifact:
- Run: https://github.com/kyrian20/voynich-autoexploration/actions/runs/51679411311
- Artifact ID: `17806307988`
- Archive SHA-256: `619b50db2c023a053739c6027f66d2051f53e9d01628efd56ce7cf0453483065`
- `result.json` SHA-256: `b51446c7827119e212dbcfe696f08e18605ce8b011916c785c2808579c3901ae`
- `result.json` and `rerun.json` are byte-identical.

The actual control results: 1,500 eligible Aeneid rows for training; 30 Tacitus Agricola sections for test; three seeds reuse the same 30 sections (90 passage-runs, not 90 independent texts). At zero noise, the linguistic prior reached 89/90 exact letter strings, but exact word recovery was 0/90; even the letter oracle had 0/90 exact word sequences. Word error remained about 70%. This localizes the bottleneck in that toy setup to segmentation/word recovery, not character recovery.

## Next falsifiable implementation

Do not repeat or expand the toy grid. Build a full upstream-pinned control in this order:

1. Import the pinned forward encoder and pinned table unchanged; verify source/table hashes.
2. Use a new author/work split (not Cicero): train the language prior on one Latin work and evaluate a different Latin work. Italian follows as a separate language-matched split.
3. Produce known-plaintext ciphertext with the original forward encoder and record deterministic seeds; separately retain token boundaries only for scoring, never give them to blind decoders.
4. Implement a line-level lattice over all possible token boundaries using the upstream reverse maps, preserving unigram/bigram ambiguities and optional compound interpretations.
5. Compare uniform path sampling, upstream-compatible probability weighting, and a frozen training-only language prior.
6. Apply independent deletion and insertion of inter-glyph spaces. Report letter edit error, exact letters, glyph-boundary F1, word-boundary F1, word-span F1, word edit error and exact words separately.
7. Add tests that reproduce the official token decryptor on known tokenized examples before evaluating the blind line decoder.
8. Only after the full encoder/decoder passes the held-out control may any frozen Voynich folio predictions be evaluated.

No Voynich folio was tested in the Tacitus control. No plaintext or translation was recovered. This audit is not a completed experiment and receives no EXP number.
