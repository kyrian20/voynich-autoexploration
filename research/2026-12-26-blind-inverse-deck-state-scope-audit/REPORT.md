# Audit of the current blind inverse pilot: deck-state and candidate-space scope (2026-12-26)

**Status:** implementation audit only; not a new experiment, not a replication, and not a decipherment.

## Repository state checked first

- HEAD before this audit: `1fa4d3f7daee42e4f652ab6436cdd9bb4c17dc0c`.
- Latest Actions run: [51903527488](https://github.com/kyrian20/voynich-autoexploration/actions/runs/51903527488), completed/success on that HEAD.
- Job `check`: all 123 substantive steps completed successfully; step 9 (operational contracts and registry coverage) passed.
- Existing blind inverse: `research/naibbe-blind-inverse-pilot.py`.
- Existing uniform path sampler: `research/naibbe_uniform_paths.py`.
- Pinned vendored source: `research/vendor/naibbe-v2-5145f526.py`.

## Concrete implementation findings

1. **The current blind inverse is a 78-card pilot, not the 52-card variant.** It explicitly sets `weights=mod.CARD_WEIGHTS[True]`, and the vendored upstream source defines `True` as weights 28/14/11/11/7/7 (78 cards). The 52-card weights are 20/8/8/8/4/4. Future reports must name the 78-card configuration accurately; the 52-card configuration must be a separate condition.
2. **It is not a full hidden-state deck inversion.** The decoder uses per-token marginal card probabilities and a character trigram prior. It does not infer a globally coherent sequence of deck permutations, deck indices, and rejection draws from the ciphertext. The forward encoder does use a shuffled deck and consumes draws sequentially.
3. **The inverse map is restricted to uniquely decodable emitted tokens.** It discards any glyph whose candidate set contains more than one distinct plaintext string (`if len({x[0] for x in v})==1`). For the pinned default encoder, `UNAMBIGUOUS=True` rejects bigram outputs colliding with unigram glyphs or other bigram decompositions, so this filter is broadly consistent with normal successful emissions. However, the upstream safety-fuse fallback can emit the last attempted bigram after `MAX_BIGRAM_RETRIES` is exhausted, and non-default ambiguous configurations are outside this inverse. The pilot also does not retain explicit no-parse/candidate-lattice states. It must therefore be described as a restricted unique-token inverse, not as a general exhaustive inverse.
4. **The uniform path sampler is valid only over the supplied inverse map.** Its downstream path-count weighting samples complete segmentations uniformly, but it cannot restore token types removed before the sampler constructs the graph.
5. **The full-state oracle is a separate upper-bound check.** `research/2026-12-25-naibbe-full-state-oracle-audit/run.js` is conditioned on true deck draws. It validates forward-table wiring and oracle inversion; it is not evidence that a blind decoder can infer those draws.

## Upstream source and version

- Upstream repository: https://github.com/greshko/naibbe-cipher
- Pinned commit: `5145f526b52741a6dca14201147f687e62c7162e`.
- Context reference: `aaf31b50f549b7f987a9c20e24f420c4656b7432`.
- The pinned README declares a modified MIT license for code and datasets, with attribution/citation requirements. The vendored source preserves the copyright and license notice.
- The vendored implementation is explicitly parameterized for both 52- and 78-card configurations; the current blind pilot selects 78 cards.

## Required next implementation (do not claim completed)

Build a separate candidate-lattice inverse, leaving historical scripts and frozen experiments unchanged:

- Retain all unigram and bigram readings, including multiple plaintext readings and explicit no-parse states.
- Preserve all valid segmentations when ciphertext spaces are deleted.
- For the primary blind model, marginalize over deck state without access to true deck draws; separately implement a state-aware search/beam decoder that tracks deck cycles, indices and rejection draws.
- Compare three ranking rules over the same candidate lattice: seeded uniform posterior/path sampling, card-probability likelihood including rejection-sampling probability, and an independently trained character-language prior.
- Run 52-card and 78-card versions as distinct preregistered conditions.
- Use independent Latin authors/work splits first; Italian is a later external replication, not a tuning set.
- Corrupt spaces with insertion-only, deletion-only and combined noise without revealing realized positions/rates to the blind decoder.
- Report letter edit error, glyph-boundary F1, plaintext word-boundary F1, exact-word and exact-line accuracy, candidate-set size, ambiguous-token coverage, no-parse rate and runtime separately.
- Freeze source corpus hashes, code, seeds, deck/reset rules, noise generation and scoring before opening any reserved Voynich folio.

## Limits

- This audit ran no new numerical experiment.
- The external Pippett inversion review's collision inventory was not independently reproduced here.
- The Caesar-to-Virgil blind pilot remains a restricted unique-token 78-card marginal inverse, not full deck-state inversion. Its unique-token restriction is compatible with the default ambiguity-rejecting encoder for ordinary accepted outputs, but it does not model the retry-exhaustion fallback or non-default ambiguous mode.
- The historical Vergil-to-Tacitus fixed-digraph test remains a separate simplified channel and must not be merged with full Naibbe results.
- No Voynich folio was evaluated and no plaintext phrase or translation is established.
- No EXP identifier is assigned; experiment numbering remains frozen pending historical reconciliation.
