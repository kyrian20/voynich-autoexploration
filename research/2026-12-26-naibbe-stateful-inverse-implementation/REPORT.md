# Naibbe stateful inverse implementation note — 2026-12-26

## Status

Implementation work only; this is not a numbered EXP and does not alter frozen EXP outputs.

- Pinned upstream encoder: `greshko/naibbe-cipher@5145f526b52741a6dca14201147f687e62c7162e`.
- Local vendored source: `research/vendor/naibbe-v2-5145f526.py`.
- Mapping table: `research/vendor/naibbe-tables-5145f526.csv`.
- The encoder uses the 78-card composition `28,14,11,11,7,7`.
- Source license notice is retained in the vendored file (modified MIT notice); preserve citation to Greshko (2025), DOI 10.1080/01611194.2025.2566408.

## Defect addressed

The earlier `naibbe_stateful_beam.py` advanced exactly one deck-class draw per observed candidate row. That is not a faithful inverse of the pinned encoder:
- a unigram consumes one card;
- a bigram consumes a prefix card and a suffix card;
- if the generated concatenation collides with any unigram glyph or with another possible prefix/suffix pair, the encoder rejects it and consumes another pair;
- deck recycling can occur between the two cards of one pair or between retries.

## New implementation

`research/naibbe_stateful_inverse.py` adds:
1. glyph-map loading and construction of the exact unigram/bigram catalogue;
2. the pinned ambiguity predicate (unigram collision or non-unique bigram decomposition);
3. one-card unigram transitions;
4. two-card bigram transitions with variable rejected-attempt consumption;
5. deck reset before every draw when the previous deck is exhausted;
6. parsing of a concatenated glyph stream, jointly inferring glyph-token boundaries and letters;
7. a bounded Viterbi beam with configurable retry cap and width.

The retry search is explicitly bounded (default 4 rejected attempts per emitted bigram) and beam-pruned. It is not an exact posterior and does not model the encoder's 10,000-retry exhaustion fallback. Those are residual approximation limits, not hidden assumptions. Increase the retry cap and beam width for sensitivity runs; do not compare scores across different settings as if they were the same model.

## Crucial word-space limitation

The pinned encoder's `respace_plaintext` lowercases the input and removes all original spaces before creating one- and two-letter chunks. Therefore original plaintext word boundaries are destroyed before encryption. They cannot be recovered exactly from this ciphertext channel, regardless of language-model quality. A language model may propose likely word segmentation, but it must be reported as inferred text segmentation, not recovered original spaces.

The ciphertext output may also have its own respacing operation; the new parser treats the glyph stream as concatenated and infers boundaries between emitted glyph tokens. This is a separate boundary layer from original plaintext words.

## Tests and workflow

- `tests/test_naibbe_stateful_inverse.py` checks rejected pair consumption, reset between cards within a pair, retry caps, and concatenated glyph parsing.
- `.github/workflows/naibbe-stateful-inverse.yml` runs the new tests and deck primitive tests, hashes the pinned source/mapping/new code, and uploads a receipt artifact.
- The workflow has `workflow_dispatch` and path-filtered push triggers.

## Required validation before any Voynich application

1. Confirm the new Actions run succeeds.
2. Run deterministic synthetic plaintext through the pinned forward encoder and blind inverse with the same seed only for test harness validation; then test blind recovery with held-out seeds.
3. Report separately: letter accuracy, glyph-token boundary F1, ciphertext-space boundary F1, and language-inferred word segmentation.
4. Quantify failures as a function of retry cap, beam width, and noise.
5. Freeze all settings before evaluating any reserved Voynich folios.

No Voynich folio has been decoded and no phrase has been recovered by this implementation.
