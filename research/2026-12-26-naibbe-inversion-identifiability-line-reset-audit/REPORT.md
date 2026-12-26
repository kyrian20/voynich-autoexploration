# Naibbe inversion identifiability and line-reset constraint (2026-12-26)

**Status:** methodological audit; not a new experiment, not a replication of Kummervold, and not a decipherment.

## Verified repository state at review time

- Repository HEAD: `4a494aa1bb44c14e48ddadef1e7eeda8d7b9cd14`.
- Latest completed CI: [run 51891292606](https://github.com/kyrian20/voynich-autoexploration/actions/runs/51891292606), `completed/success`, on that HEAD.
- The existing full-state oracle script is `research/2026-12-25-naibbe-full-state-oracle-audit/run.js`. It is an oracle forward-model check conditioned on true deck draws, not a blind inversion.
- Existing blind inverse code: `research/naibbe-blind-inverse-pilot.py`; it trains on Caesar and tests Virgil. The historical Tacitus control is a separate simplified fixed-digraph channel, not the full cipher.
- Existing negative Voynich application: `research/results/2026-12-23-naibbe-voynich-application-negative.md`; it decoded only uniquely invertible emitted tokens and reset its language model at EVA word boundaries.

## External inversion review: important technical findings

A public independent review of Naibbe inversion (John Pippett, review dated 2026-09-16) makes several points that are directly relevant to our implementation. It is a third-party technical review, not an upstream Greshko specification and not independently reproduced by this repository.

1. Naibbe inversion is determinate only when table, normalization, plaintext tokenization, respacing, and deck-selection state are known. Those latent values are not known for MS 408. An inverse must return a candidate set, not pretend that its top-ranked candidate is recovered plaintext.
2. The complete token inverse must retain every unigram and bigram decomposition, test every split point, and retain a no-parse state. A display decoder that returns the first unigram match or overwrites duplicate reverse-map keys is not an exhaustive inverse.
3. The review reports 99 non-unigram output strings with multiple distinct bigram readings (202 decompositions) in the checked table. The original `UNAMBIGUOUS` flag only prevents a bigram concatenation from matching a unigram; it does not prevent collisions between different bigram decompositions.
4. The upstream implementations differ: 52-card weights are 20/8/8/8/4/4; the 78-card v2 weights are 28/14/11/11/7/7. The source also maps J→I, K→C, W→UU, applies output space removal, and initializes a new deck per input line in its main script. These are not interchangeable protocol choices.
5. The published table is populated from common Voynich B affixes. A fit/compatibility score on the same VMS data is therefore not independent evidence for Naibbe.

Source: https://github.com/johnpippett/voynich/blob/main/docs/research/naibbe-inversion.md (accessed 2026-12-26).

## New comparison with Kummervold v1.2 (10 December 2026)

The current public manuscript v1.2 reports a strong within-line word-transition signal but near-null coupling across paragraph-internal physical line wraps. It gives pooled primary cross-line Z=+0.07 (P=0.443) and blind-set Z=+0.37, while medieval Latin controls preserve cross-line coupling. It also reports Naibbe interior lexical co-occurrence PPMI Z=+5.66, compared with +0.82 for the primary Voynich sample, and says Naibbe does not reproduce the reported within-line carryover reset pattern.

This is a serious constraint on a message-preserving Naibbe model **if** its plaintext/cipher state is expected to continue across a physical line break. It does not by itself exclude a line-resetting cipher. Such a reset must be specified before evaluation and penalized for extra state/reset rules; it cannot be introduced post hoc to rescue a failed model.

Source: Kummervold, *Combinatorial grammar without lexical conservation in the Voynich codex*, manuscript v1.2 dated 2026-12-10, https://arxiv.org/abs/2612.17262 (full text inspected 2026-12-26).

## Synthesis with our existing controls

- The pinned Greshko source remains `5145f526b52741a6dca14201147f687e62c7162e`; contextual reference remains `aaf31b50f549b7f987a9c20e24f420c4656b7432`.
- The repository's current Naibbe-to-Voynich application is negative under its restricted unique-token decoder. This does not exclude every latent-state inversion, but it does prohibit claiming a successful reading.
- The Tacitus held-out-author control showed that letter recovery in a simplified fixed-digraph channel can be excellent while word recovery remains poor; even the letter oracle had 0/90 exact word sequences. This confirms that character recovery and lexical segmentation must be scored separately. It is not a full Naibbe result.
- The prior Caesar→Virgil blind inverse pilot's uniform baseline was audited and corrected in the later implementation to use seeded valid-path sampling. Historical outputs from the lexicographic-tie version remain invalid as a random baseline and must not be silently reused.

## Next falsifiable action

Create a separate, preregistered full-Naibbe blind-inverse benchmark on synthetic held-out Latin:

1. Pin the 52-card upstream implementation, exact table CSV SHA-256, normalization, respacing probability, seed, deck reset rule, and line reset rule.
2. Use a true exhaustive inverse lattice: all unigram and bigram readings, all character split points, explicit no-parse transitions, and dynamic programming over merged output tokens when spaces are deleted.
3. Compare three decoders under equal candidate sets: (a) uniform seeded posterior/path sampling (not lexicographic tie-breaking), (b) card-probability ranking, and (c) a character language prior trained on a different author/work. Report variance over independent source passages and seeds.
4. Independently corrupt ciphertext spaces with insertion-only, deletion-only and combined conditions; the decoder must not be told the realized noise locations or rates in the primary blind condition.
5. Report separately: plaintext letter edit error, glyph/token-boundary F1, original word-boundary F1, exact-word accuracy, exact-line accuracy, candidate-set size, and no-parse rate. Include an oracle upper bound but never conflate it with blind recovery.
6. Only after the synthetic benchmark is frozen, test a preregistered line-reset Naibbe variant against the Kummervold line-break statistic, with matched non-reset Naibbe and non-message controls. Charge the reset variant for added parameters.
7. Do not use Cicero for tuning and do not inspect reserved Voynich folios as a tuning target.

## Limits

- This audit did not execute a new numerical experiment.
- The third-party inversion review's collision counts have not been independently reproduced here.
- Kummervold's v1.2 claims remain author-reported in this repository; its data/code package and image-level annotations have not been independently reproduced here.
- No plaintext phrase, translation, or independently verified decipherment is established.
- No EXP identifier is assigned; EXP numbering remains frozen pending historical reconciliation.
