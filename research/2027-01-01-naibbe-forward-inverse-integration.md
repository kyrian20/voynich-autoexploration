# Naibbe v2 pinned forward-to-inverse integration check

Date: 2027-01-01
Status: implementation committed; Actions validation pending at authoring.
Branch: `research/naibbe-forward-inverse-smoke-20270101`
Base: PR #336 head `3def5f02ea3cb883dc94b263a1f439c20c4775d7`
Forward source: `greshko/naibbe-cipher@5145f526b52741a6dca14201147f687e62c7162e`
Context: `aaf31b50f549b7f987a9c20e24f420c4656b7432`

## Question

Does the stateful inverse recover a known two-letter plaintext after the actual pinned forward implementation rejects one ambiguous/unigram-colliding deck pair and then emits a uniquely decodable pair?

## Method

- Import the vendored upstream forward module `research/vendor/naibbe-v2-5145f526.py` and the pinned 414-row glyph table.
- Select an accepted `ab` bigram with no competing split into two unigram glyphs, plus one actual rejected class pair from the pinned ambiguity catalog.
- Construct a physical 78-card deck with the exact upstream class multiplicities, arranging the rejected pair first and the accepted pair second.
- Fix only the random respacing decision to force a bigram and the deck order to make the latent path reproducible.
- Run the upstream `encrypt_naibbe`; assert it emits exactly one glyph and increments its ambiguity retry counter once.
- Decode that emitted glyph with the stateful inverse, retry cap 1, and beam width 4096; assert recovery of letters `ab` and the single glyph-token boundary.

## What a pass would establish

A passing Actions test demonstrates one real forward-to-inverse round trip through the pinned mapping and one rejected retry, with the physical deck multiplicities respected. It validates the local transition convention and retry consumption for this controlled path.

## What it does not establish

- It is not a statistical test of randomly shuffled decks.
- It does not validate all 10,000 attempts or the final all-rejected fallback.
- It does not prove exact posterior inference; the inverse remains beam-pruned Viterbi.
- It does not test recovery of original plaintext word spaces, which the forward removes.
- It is not a Voynich decipherment and makes no claim that Naibbe generated the manuscript.

## Reproducibility

Workflow: `.github/workflows/naibbe-forward-inverse-integration.yml`
Test: `tests/test_naibbe_forward_inverse_integration.py`
The workflow records SHA-256 for the pinned forward source, mapping table, inverse, test, and test log in an uploaded artifact. No EXP number is assigned and no frozen experiment is modified.
