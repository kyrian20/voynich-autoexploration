# Follow-up protocol: Currier-conditioned positional profile of daiin-family tokens

Date: 2026-12-27
Status: preregistered follow-up to an already observed exploratory signal; no new result and no EXP ID assigned.

## Motivation from frozen results

The 2026-12-27 ZL3b EXP-590 snapshot reports 853 exact `daiin` occurrences: 161 line-initial and 134 line-final. The dialect breakdown is asymmetric: Currier A has 60 initial / 104 final among 502 occurrences; Currier B has 91 initial / 27 final among 314 occurrences. This suggests that the pooled initial-position excess may conceal a Currier-conditioned positional profile.

This is a hypothesis-generating observation only. The original within-line token permutation tests whether the token is unusually initial relative to a simple token-order null; it does not establish a dialect-specific grammatical role, and the historical selection of `daiin` remains a source of selection bias.

## Primary question

Does the within-line positional rank of exact `daiin` differ between Currier A and Currier B after accounting for line length and folio clustering?

## Frozen sources and token policy

- Primary transcription: ZL3b, pinned by SHA-256 `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`.
- Sensitivity transcription: IT2a, pinned by SHA-256 `7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5`.
- Exact tokens only: `daiin` primary; `dain` and `daiiin` secondary.
- Use the shared lossless IVTFF parser and a frozen tokenization policy; report all exclusions by locus and reason.
- Include only lines with at least two eligible tokens. Preserve unknown Currier folios as a separate descriptive stratum; do not impute A/B.

## Primary outcome and estimand

For each occurrence, define normalized line position as token index divided by (number of eligible tokens on that line minus one), so the first token is 0 and the last is 1. The primary estimand is the Currier B minus Currier A difference in mean normalized position for `daiin`.

Also report, without replacing the primary estimand:
- initial / middle / final proportions;
- first-vs-not-first and final-vs-not-final odds by Currier class;
- per-folio summaries and leave-one-folio-out influence;
- line-length-stratified results.

## Inference

- Use folio as the resampling unit; bootstrap whole folios, never individual occurrences or lines.
- Report percentile and BCa intervals where stable, plus the number of contributing folios and effective folio count.
- Fit a prespecified sensitivity model with normalized position as outcome, Currier class and log line length as fixed effects, and folio-clustered uncertainty. Do not select the model based on which produces the smallest p-value.
- Run a sensitivity analysis restricted to folios represented in both transcription witnesses, but do not call the two witnesses independent manuscripts.
- Apply max-T or Holm correction across the two secondary variants (`dain`, `daiiin`) and secondary endpoint contrasts. The primary `daiin` estimand remains explicitly discovery-conditioned and exploratory.

## Controls and falsification

1. Re-run the exact same pipeline on a preregistered set of frequency- and length-matched control tokens selected by a deterministic algorithm that does not use their positional profile. Publish the selection manifest before scoring.
2. Repeat after excluding paragraph-initial and paragraph-final lines.
3. Repeat with alternative treatment of uncertain spaces and annotations.
4. Test whether any apparent A/B difference is driven by one section, one quire, or a small number of high-influence folios.
5. If the sign reverses under IT2a, collapses under folio bootstrap, or is reproduced equally by matched controls, do not claim a robust dialect-specific positional effect.

## Interpretation boundary

A robust A/B difference would support a dialect-conditioned positional distribution for the token, not a translation, semantic gloss, or proof of grammar. Any proposed grammatical interpretation must make new predictions about unseen tokens/folios and survive a separate blinded test.

## Stop rule

Do not assign an EXP number or publish a positive claim until executable code, source hashes, frozen control-token manifest, test coverage, and a machine-readable result artifact are all present. Preserve the existing EXP-590/593 outputs unchanged.
