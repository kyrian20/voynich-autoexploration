# Naibbe stateful-beam integration audit — 2026-12-26

## Scope and status

This is an implementation audit, not a completed cryptanalytic experiment. No EXP identifier is assigned and no frozen EXP output is changed.

Repository state checked through GitHub Actions and commit APIs:
- master HEAD: `5fe1819ae7cef66abcf0c48db26258faa793706f` (adds full 78-card cycle beam tests).
- Open PR #327 head: `b5cfe8f4ec57ba4b0007d704c32f8fab3f6c146d`; not merged.
- PR checks: stateful deck run 52014840679 SUCCESS; pinned-source smoke 52014840644 SUCCESS; general Voynich Check 52014840608 FAILURE.

## Verified source

Upstream Naibbe commit `greshko/naibbe-cipher@5145f526b52741a6dca14201147f687e62c7162e` exists (commit date 2026-11-04). Upstream README states modified MIT license and cites Greshko (2025), *Cryptologia*, DOI 10.1080/01611194.2025.2566408. The local vendored source is `research/vendor/naibbe-v2-5145f526.py`; pinned-source smoke passed and its workflow uploaded a source-hash artifact.

## Important inverse-model gap

The vendored encoder's 78-card deck is shuffled and consumed sequentially. Unigram output consumes one card. A bigram consumes prefix and suffix cards sequentially; if ambiguity checks reject the concatenated glyph, the encoder consumes another pair and retries (up to MAX_BIGRAM_RETRIES), potentially crossing a deck-exhaustion boundary. Thus the observed ciphertext token does not necessarily correspond to exactly two consumed cards.

The current `research/naibbe_stateful_beam.py` accepts precomputed candidate rows and advances exactly one deck-class draw per row. It does not model rejected ambiguity attempts, their extra card consumption, or infer candidate glyph parses from the actual glyph stream. Consequently it is a useful finite-deck transition primitive / Viterbi-style prototype, but not yet a faithful inverse of the pinned Naibbe encoder. Its beam also retains only the best path per (remaining-deck state, last character), not a full posterior.

The finite-deck marginal `count / remaining_total` is correct for a uniformly shuffled deck when conditioning only on class counts; the missing state is the variable-length rejection/retry process, not the random order itself.

## Actions and run evidence

- Run 52014840679: deck-transition test job SUCCESS; artifact `naibbe-stateful-deck-receipt`.
- Run 52014840644: pinned-source smoke SUCCESS; artifact `naibbe-pinned-source-52014840644`.
- Run 52014840608: general check FAILURE at `research/analysis/2026-10-22-residual-order/run_integrated.py`, `split(expected)`, raising `ValueError('Incorrect issue-file count')`. All preceding listed steps succeeded; later steps were skipped. Artifact `residual-order-integrated-52014840608` uploaded. The open PR description proposes an inventory audit fix, but this run shows the failure still occurs on its tested head; do not describe the general check as fixed until a subsequent successful run confirms it.

## Required next implementation

Extend the inverse transition model to represent:
1. one-card unigram emissions;
2. two-card bigram attempts;
3. ambiguity-rejection predicates matching the pinned glyph tables;
4. variable numbers of rejected attempts and corresponding deck consumption;
5. deck reset between any consecutive draws, including within a pair or retry;
6. an observed-glyph parser that returns all viable unigram and bigram decompositions.

First validate exact forward/inverse recovery on tiny deterministic fixtures and exhaustive toy decks, then on seeded synthetic Naibbe plaintext. Keep letter recovery, glyph-boundary recovery, word-boundary recovery, and original-space recovery separate. Train the first language model on Caesar only; hold out a distinct Latin author/work. No Cicero tuning. Freeze settings before any Voynich folio evaluation.

## Non-claims

No Voynich folio was decoded. No phrase was recovered. Passing unit tests validates code contracts only; it does not validate Naibbe as an explanation of the manuscript.
