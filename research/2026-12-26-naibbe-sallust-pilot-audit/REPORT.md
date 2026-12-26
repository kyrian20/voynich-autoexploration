# Audit of the Caesar–Sallust Naibbe noise pilot — 2026-12-26

## Verified execution

- GitHub Actions run: [51962016618](https://github.com/kyrian20/voynich-autoexploration/actions/runs/51962016618), completed SUCCESS.
- Tested commit: `8a4735426420ba4fe4b05ace03d45b3569cc1815`.
- Pinned Naibbe upstream: `5145f526b52741a6dca14201147f687e62c7162e`.
- Context reference: `aaf31b50f549b7f987a9c20e24f420c4656b7432`.
- Inverse script SHA-256: `8a28fc7677a9a117ad79e8060b42059eb17069bea58d82ccf7ef1f0747ea06b7`.
- Mapping CSV SHA-256: `4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec`.
- Caesar training corpus SHA-256: `026e9c30e84e2418936db5784c1857c30780066df0ae724c959846aac75b1e33`.
- Sallust test corpus SHA-256: `b845988e9a928195faea10c7933c68ac67cdc58719af7593da4bf8db9b740ff1`.
- 500 Caesar training lines; 10 Sallust sections; 3 seeds; 30 evaluations per condition; 3,726 test letters.

## Method audit — important correction

The earlier pilot filename and description overstated its scope. It is not a full stateful blind inverse:
- It assigns independent marginal card probabilities to each unigram/bigram candidate.
- It does not infer or update the remaining 78-card deck state across the sequence.
- It supplies insertion/deletion rates to the decoder rather than estimating them blindly.
- It excludes bigram decompositions rejected by the upstream ambiguity rule.

The output JSON itself records that the evolving deck order/state is not inferred. Therefore its success is a useful synthetic channel benchmark, but it does not validate the full Naibbe inverse.

## Selected reproducible results

With no ciphertext-space noise, all three decoders recover all 30 lines exactly (3,726/3,726 letters; glyph-boundary F1 = 1). This is a clean synthetic-control result, not a Voynich result.

With 10% spurious ciphertext-space insertion:
- Uniform: 0/30 exact lines; letter error rate 0.19324.
- Card-weighted: 4/30 exact lines; letter error rate 0.05019.
- Caesar-trained language model: 24/30 exact lines; letter error rate 0.00510.

With 25% spurious ciphertext-space insertion:
- Uniform: 0/30 exact lines; letter error rate 0.41063.
- Card-weighted: 2/30 exact lines; letter error rate 0.06871.
- Caesar-trained language model: 22/30 exact lines; letter error rate 0.00564.

The output also reports word-boundary F1 about 0.089 in the clean condition, word-span F1 = 0, and word error rate = 1.0. These are not evidence that the cipher leaks original word boundaries: the pinned encoder's `respace_plaintext` deletes all plaintext spaces before encoding. Original word spaces are therefore absent from the ciphertext by construction. The word segmenter is a Caesar-trained guesser and its metrics must not be described as exact recovery.

## Scientific status

- Synthetic forward/inverse test only.
- No Voynich folio evaluated.
- No Voynich phrase recovered.
- The previous description “full blind inverse” is withdrawn.
- No EXP identifier is assigned: this is an audit/correction of an existing pilot, not a new experiment.

## Follow-up

A separate stateful inverse has now been added in `research/naibbe_stateful_inverse.py`. It tracks remaining card-class counts, models one-card unigrams, two-card bigrams, ambiguity-rejected retries, deck recycling between any draws, and parses concatenated glyph streams. Its retry search is bounded (default 4 retries) and beam-pruned, so it remains an approximation. Dedicated Actions regression tests have passed on the earlier implementation commit; the latest whitespace-normalization and test additions are awaiting their own run. See `research/2026-12-26-naibbe-stateful-inverse-implementation/REPORT.md`.

Next validation must compare this stateful inverse against deterministic synthetic outputs from the pinned forward encoder, with fixed source and mapping hashes. Only after that should it be used on held-out language controls. No Voynich evaluation until the model and all settings are frozen.
