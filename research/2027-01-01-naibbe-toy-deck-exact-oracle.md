# Exact toy-deck oracle for Naibbe inverse transitions

Date: 2027-01-01  
Status: implementation committed; CI not yet run. This is an exact finite toy-state oracle, not a 78-card inverse.

## Scope

The module enumerates all ordered class draws from a finite multiset, draws the two cards sequentially, recycles the deck only when empty (including between the two cards of one attempt), sums all rejected-attempt histories, and emits the final rejected pair at the configured attempt limit.

It returns the joint distribution of emitted glyph and final remaining-card state. This is a true marginal over latent retry histories, unlike the bounded Viterbi approximation in `naibbe_stateful_inverse.py`.

## Toy fixtures

The tests use a two-class deck with one card of each class. One ordered pair is rejected and the reverse pair accepted. This makes the per-attempt probabilities exactly 1/2 and allows the retry/fallback distribution to be checked analytically:

- with two attempts: accepted glyph 3/4; fallback glyph 1/4;
- with three attempts: accepted glyph 7/8; fallback glyph 1/8.

A separate state with one old-deck card remaining verifies that exhaustion between prefix and suffix causes the second draw to come from a fresh deck.

## Limits

- The toy oracle uses caller-supplied ambiguity classes; it does not yet parse the real Naibbe glyph catalog.
- The max-attempt parameter is configurable for tractable toy tests; production must use 10,000.
- The function models one encoded plaintext bigram attempt sequence. Per-line initialization must be applied by the caller, matching the pinned CLI call boundary.
- It does not infer plaintext, original word spaces, or glyph segmentation.
- No real 78-card forward comparison has been performed.

## Next gate

Compare this oracle against independent explicit enumeration of physical deck permutations for toy decks, then adapt the transition engine to the real 78-card class inventory and pinned ambiguity predicate. Do not replace the current inverse until that test passes.
