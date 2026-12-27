# Naibbe inverse audit: line-local deck reset

Date: 2026-12-27
Classification: implementation audit / preparation; **not an EXP experiment**.

## Verified source pins

- Upstream encoder repository: https://github.com/greshko/naibbe-cipher
- Required encoder commit: `5145f526b52741a6dca14201147f687e62c7162e` — verified to exist.
- Encoder file at that commit: `naibbe_v2.py`, blob SHA `b566ad82e4b6ff0782ecdddebf77718dac44f292`.
- Table CSV at that commit: `references/naibbe_tables.csv`, blob SHA `5cd34fb81d80faf3b4d57dbf1719c05ffde25302`.
- Context SHA `aaf31b50f549b7f987a9c20e24f420c4656b7432` was not found in the upstream repository queried; keep it as a contextual reference only until its repository is identified.

## Material mismatch found

At the pinned upstream encoder:

- `encrypt_naibbe()` initializes a new deck at entry (line 138).
- The file-level driver iterates input lines and calls `encrypt_naibbe(cleaned, ...)` separately for each line (lines 274–284).
- Therefore the published file workflow resets the deck at each input line.
- The current fork inverse `research/naibbe_stateful_inverse.py` exposes `decode_stream()`, joins all whitespace away at line 211, initializes one state at the beginning (lines 214–218), and continues the state across the entire concatenated stream.

This is not equivalent to the pinned file workflow when more than one line is decoded. It can produce incorrect likelihoods and paths because it carries finite-deck depletion across a boundary where the encoder starts a fresh shuffled deck. The current function also deliberately removes all whitespace, so it cannot preserve line boundaries for reset handling.

## Required correction before the blind pilot

1. Add a line-aware entry point that accepts a sequence of ciphertext lines and independently initializes the deck state for each line, matching the pinned encoder's file driver.
2. Keep the existing continuous-stream mode only as an explicitly named alternative, not as the implicit default.
3. Add a deterministic toy-deck regression test where a line boundary occurs before exhaustion; verify that the second line starts from the initial distribution.
4. Add an exhaustion-boundary test where a deck resets inside a unigram/bigram attempt, matching the upstream encoder.
5. Freeze the exact upstream CSV and source hashes above in the experiment manifest.
6. Only then run the blinded forward/inverse pilot on one language and distinct training/evaluation works. Report letter recovery separately from inferred glyph boundaries and word spaces. Original plaintext word spaces are destroyed by the encoder and cannot be claimed as recovered.

## Independent review incorporated

The public review at https://github.com/johnpippett/voynich/blob/main/docs/research/naibbe-inversion.md independently emphasizes complete candidate preservation, pinning normalization/respacing/deck state, and distinguishing candidate ranking from cryptographic recovery. Its reported VMS compatibility figures are VMS-fitted and are not independent evidence for Naibbe.

## Scope and safeguards

- No frozen EXP files changed.
- No Voynich folios or reserved annotations evaluated.
- No experiment number assigned.
- No translation or decipherment claim.
- The next scientific result must come from an actual reproducible forward/inverse run, not this audit.
