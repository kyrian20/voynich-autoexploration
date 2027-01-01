# Naibbe v2 real-catalogue ambiguity partition (2027-01-01)

## Question

Does the pinned 78-card glyph table induce lossless equivalence between any of the 36 ordered pairs of deck-table classes, and how many candidate bigram outputs are rejected by the upstream ambiguity predicate?

## Frozen source

- Forward implementation: Greshko Naibbe v2, commit `5145f526b52741a6dca14201147f687e62c7162e`.
- Mapping: `research/vendor/naibbe-tables-5145f526.csv`.
- Git blob SHA recorded by GitHub: `5cd34fb81d80faf3b4d57dbf1719c05ffde25302`.
- Forward constants: 78-card weights `28,14,11,11,7,7`; `UNAMBIGUOUS=True`; `MAX_BIGRAM_RETRIES=10000`; alphabet normalization excludes J/K/W (J→I, K→C, W→UU).

## Effective action

Added an independent test to `tests/test_naibbe_toy_deck_exact.py`. It reads the pinned table CSV directly and reconstructs every prefix+suffix concatenation across all six table classes and all 23 normalized letters. It then applies the upstream rule: reject if the concatenation is a unigram glyph or if more than one prefix/suffix code pair yields the same string.

This test does not import the production inverse implementation, so it is an independent table-level check.

## Results

- CSV rows: 414 (138 unigram, 138 prefix, 138 suffix mappings).
- Distinct unigram glyph strings: 137.
- Ordered deck-table pairs: 36.
- Plaintext letter pairs: 529.
- Candidate class-pair emissions: 19,044.
- Unique bigram concatenation strings: 18,935.
- Concatenation strings with multiple code-pair preimages: 105.
- Rejection partition over the 19,044 candidates:
  - accepted: 18,711
  - unigram collision only: 119
  - non-unique bigram decomposition only: 202
  - both conditions: 12
- Every one of the 36 ordered table-class pairs has a distinct complete response signature across all 529 plaintext pairs (glyph string, rejection category, and preimage multiplicity).

The 36 signatures are distinct, so no two ordered table-class pairs can be merged as a single identical response class under this full signature. Copies of the *same* table class remain exchangeable; their multiplicities are the six physical deck weights above.

## Interpretation and limits

This closes one specific uncertainty: the six table names are not mutually interchangeable, and all 36 ordered table-class pairs have distinct response signatures under the pinned mapping. The six multiplicity counts are therefore the natural state coordinates for a count-state model; individual physical cards within a table class are exchangeable because they share the same mapping.

This is not yet a full inverse validation. The test does not integrate the exact DP into `research/naibbe_stateful_inverse.py`, execute 10,000 retries against the upstream forward encoder, reproduce per-line deck resets, or establish recovery on real forward-generated plaintext. It also says nothing about recovering original spaces.

## Reproducibility

- Test: `python -m unittest discover -s tests -p "test_naibbe_toy_deck_exact.py" -v`
- Test source commit: `f17d8987fc0a5e142b995e4915a343b69781fb37`
- CI result: pending at report authoring; must be checked on the associated Actions run before this experiment is called validated.
