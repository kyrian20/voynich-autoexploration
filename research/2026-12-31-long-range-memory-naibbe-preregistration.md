# Preregistered research protocol: long-range recurrence versus Naibbe

Date: 2026-12-31
Status: protocol frozen for implementation; no experiment run and no EXP number assigned.
Base: `master` HEAD `134836f63ff986d0f225ac710605431923d2c58a`.
Forward control: `greshko/naibbe-cipher@5145f526b52741a6dca14201147f687e62c7162e`.
Context pinned by project audit: `aaf31b50f549b7f987a9c20e24f420c4656b7432`.

## Motivation and gap

The existing `experiments/exp_175_long_range_mi_decay` compared Voynich within-line onset-class MI with Timm self-citation simulations. Its result explicitly retracts the apparent lag-10–12 excess because the within-line shuffle exceeds the observed value there. It also explicitly records that the Naibbe comparison was not performed: EXP-170 retained metric summaries but not raw token sequences.

A December 2026 public account of Naibbe reports a potentially discriminating difference: Naibbe does not reproduce some Voynich long-range recurrence, and its independent line-wise encoding destroys original spaces and resets its process by line. This is a hypothesis to test, not an accepted fact. Kummervold v1.2 separately claims word-boundary memory resets across line breaks in all five hands. These claims are compatible if the relevant dependence is long-range but intra-paragraph/intra-line, or may conflict under carefully matched definitions. We must distinguish them.

## Primary question

After conditioning on token frequency, line position, paragraph/folio, Currier language, scribal hand, and physical-leaf identity, does Voynich show excess recurrence of word forms or functional-shape sequences at long within-line distances that is absent from Naibbe generated from natural Latin/Italian under the pinned forward channel?

## Frozen units and partitions

- Primary transcript: ZL3b, with transcription version and SHA-256 recorded at execution.
- Sensitivity transcript: IT2a on the same physical leaves; it is a transcription sensitivity check, never an independent sample.
- Structural units: physical leaf (recto/verso paired where codicologically justified), folio, paragraph, line, token.
- Train/calibration/test split: split by physical leaf, not by page or line. Publish a manifest hash before computing test statistics.
- Currier A and B are analyzed separately. No pooling or recalibration after seeing held-out results.
- Exclude uncertain token boundaries and drawing gaps from the primary analysis; report a predeclared sensitivity analysis with alternate boundary policies.

## Primary statistic

For each line, encode each token both as (a) exact EVA word form and (b) a predeclared functional-sign representation. For lag bins 20–49, 50–99, 100–249, and 250+ tokens, compute a frequency-conditioned recurrence lift:

`lift_b = observed_same_form_pairs_b / expected_same_form_pairs_b`

The expectation is obtained by permutations constrained within the same physical leaf × Currier × hand × line-position decile × token-frequency bin, preserving each line's token counts and lengths. Report exact-word and functional-class results separately. Also report pair counts and effective independent physical-leaf count; do not treat individual token pairs as independent observations.

A secondary statistic measures recurrence of 2-, 3-, and 4-token sequences at the same lag bins, with a pre-registered minimum frequency threshold and no post-hoc pattern selection.

## Controls

1. **Naibbe**: generate raw token sequences (not metric summaries) with the pinned forward code and record all seeds, source text hashes, line boundaries, and deck resets. Use multiple public-domain Latin sources and a separate Italian set only after the Latin implementation passes forward/inverse sanity checks. Since original plaintext spaces are erased, score only recoverable letters, glyph boundaries, and inferred segmentations; do not score original word spaces as recoverable.
2. **Timm-style copy control**: use a frozen published parameterization, then a separately declared sensitivity grid; no tuning on held-out Voynich leaves.
3. **Independent generator**: preserve line length, token marginals, and positional distributions while drawing tokens independently across lines.
4. **Within-leaf constrained shuffle**: preserve per-leaf marginals and line geometry while destroying long-range order.
5. **Positive controls**: Latin prose with intact word boundaries and a deliberately long-memory synthetic sequence, to verify power at each lag bin.

## Decision rule

Evidence for long-range dependence requires all of:
- the primary lift exceeds the 99% null interval in both the discovery-frozen model and physical-leaf holdout;
- the direction replicates in the alternative transcription without counting it as an independent manuscript;
- the effect is not explained by repeated high-frequency forms, line lengths, Currier/hand composition, or a few physical leaves;
- Naibbe and independent-token controls fail to reproduce the held-out effect under identical line geometry and evaluation.

If these conditions fail, preserve the negative result and do not claim a language signature. A positive result is evidence of a generative memory mechanism, not a decipherment.

## Reproducibility requirements

Record upstream source URL, exact commit, license/permission status, Python version, commands, seeds, input SHA-256, output SHA-256, full results, exclusions, and all failed runs. Never modify frozen EXP scripts or assign an EXP number until the historical registry is reconciled. Do not inspect or use sealed folios. This protocol itself is not an experiment result.
