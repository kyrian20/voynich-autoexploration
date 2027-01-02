# Naibbe v2 inverse: likelihood and exhaustion specification

Date: 2027-01-01
Status: analytical specification; implementation and tests NOT yet run.
Branch base: e20be8d42b28251b69b0d9d86e3f2aaea5cd9617
Forward source: greshko/naibbe-cipher@5145f526b52741a6dca14201147f687e62c7162e
Context: aaf31b50f549b7f987a9c20e24f420c4656b7432

## Concrete defects in the current inverse

The current `research/naibbe_stateful_inverse.py` explicitly describes itself as a bounded Viterbi approximation. Its default `retry_cap=4` is not the forward encoder's `MAX_BIGRAM_RETRIES=10000`. It also scores card draws and optional language transitions but does not score the plaintext respacing decisions. Therefore its path score is not the likelihood of a complete forward Naibbe v2 path.

The pinned forward source has:
- `RESPACING=17`;
- at each nonterminal plaintext position, a unigram is selected with probability 17/36 and a bigram with probability 19/36;
- if exactly one character remains, that final singleton is forced (probability 1, not 17/36);
- for a bigram, each failed ambiguity attempt consumes two cards; the loop permits at most 10,000 attempts;
- if all 10,000 attempts fail, the encoder emits the glyph pair from the final failed attempt anyway.

## Respacing likelihood

For a candidate plaintext line of length n and a segmentation into 1- and 2-character chunks, score each chunk at its start position i:
- unigram at i < n-1: add log(17/36);
- bigram at i < n-1: add log(19/36);
- forced final singleton at i = n-1: add log(1)=0.

A candidate segmentation that leaves zero or more than one unconsumed character is invalid. The final-singleton exception is positional, not a generic bonus for every unigram at the end of a decoded stream. Original word spaces are unrecoverable because the forward cleaner/respacer removes them; report them separately from inferred chunk boundaries.

## Card and ambiguity likelihood

Treat a shuffled deck as a random permutation of its class multiset. Conditional on remaining class counts c_t, the next class probability is c_t / sum(c). A two-card attempt is two sequential draws, not two independent draws from the initial proportions. If a draw exhausts the deck, the next draw begins with a fresh independently shuffled deck, including when exhaustion occurs between the two cards of one attempt. A fresh deck is also created at the start of every nonempty source line under the pinned CLI call path.

For a proposed plaintext bigram:
1. Enumerate every ordered pair of deck classes for the prefix and suffix.
2. Apply the exact forward ambiguity predicate: reject if the concatenated glyph equals a unigram glyph, or if any other prefix/suffix placeholder pair produces the same concatenated glyph.
3. Rejected attempts consume both cards and transition to the resulting deck state.
4. An accepted attempt emits its glyph and stops retrying.
5. The likelihood of an observed glyph must sum over all latent class-pair paths consistent with it, including all possible counts of rejected attempts. Do not select only the highest-probability latent path if claiming a marginal likelihood.

## Exhaustion/fallback event

The forward loop executes at most 10,000 attempts. If attempt 10,000 is still rejected, it emits that last rejected concatenation. This is a distinct observable channel event, not equivalent to truncating search at four retries and not equivalent to rejecting the token. Its likelihood includes:
- 9,999 preceding rejected attempts;
- the 10,000th rejected pair;
- the emitted concatenation from that final pair.

The emitted glyph may therefore be ambiguous. The inverse must preserve this fallback branch rather than filtering it out with the normal accepted-bigram catalog.

## Required validation before real-corpus use

1. Build toy decks with small class multisets and toy glyph maps that include: unique bigrams, unigram collisions, cross-bigram collisions, exhaustion between pair draws, exhaustion at an attempt boundary, and forced fallback.
2. Exhaustively enumerate every shuffled class sequence for each toy deck; compare forward output frequencies with inverse likelihood sums. Verify normalization, reset behavior, retry counts, and fallback mass.
3. Add respacing tests for lengths 1, 2, 3, 4, and 5, including both possible segmentations where valid. Check that the forced singleton receives probability 1.
4. Only after toy agreement, test against forward-generated lines from the pinned implementation, recording seed/RNG state, cleaned line, respaced plaintext, deck class sequence, ambiguity retries, glyph boundaries, and ciphertext.
5. Report letter accuracy, emitted glyph-token boundary accuracy, inferred plaintext chunk segmentation, and original-space accuracy as separate metrics. Original spaces are not identifiable and must not be reported as exactly recovered.

## Computational limitation

Exact marginalization over 10,000 retries and the 78-card deck may be expensive. A bounded beam, Monte Carlo estimate, or top-k Viterbi path may still be useful, but must be labelled as an approximation and calibrated against exhaustive toy cases. Do not call it an exact posterior unless all latent paths contributing to the reported probability are included or a mathematically justified exact state aggregation is proven.

## Reproducibility

No EXP scripts, experiment numbering, frozen inputs, holdout folios, or master files are modified by this specification. This document is a design artifact only; no Actions run, test pass, ciphertext recovery, or decipherment is claimed.
