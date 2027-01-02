# Prior-work audit for the 2026-12-27 daiin positional follow-up

Date: 2026-12-27
Scope: compare the proposed Currier-conditioned normalized-position analysis with the existing frozen daiin experiments on master. This is a methods audit, not a new experiment.

## Existing work that already answers adjacent questions

- EXP-589: line-initial enrichment under a within-line token-position null, separately for ZL3b/ZL3a and Currier A/B.
- EXP-592: leave-one-folio-out influence for the Currier-B P0 initial excess; the reported enrichment remains 2.651x–2.939x across omissions. This is an influence analysis, not a folio-bootstrap confidence interval.
- EXP-593: stratifies by IVTFF locator (@, +, *) and explicitly warns these are spatial locator codes, not paragraph markers.
- EXP-596: compares daiin with five common-token controls in ZL3b/ZL3a; the Currier-B initial enrichment is not unique to daiin. dain and saiin are also enriched, with saiin stronger in the reported P0 family.
- EXP-597: a second lexical-control sensitivity analysis in generic P* body lines. It explicitly labels the control comparison exploratory and notes that the controls are not perfectly frequency-, morphology-, or function-matched.
- EXP-594: actual paragraph-marker analysis exists; do not substitute locator codes for paragraph boundaries.

## What remains genuinely new

The follow-up must not re-run the already established first-token permutation test and call it new. Its distinct primary estimand is the Currier-B minus Currier-A difference in the *mean normalized within-line position* of exact daiin, with folio as the resampling unit. Report percentile and BCa intervals, contributing/effective folio counts, and leave-one-folio-out influence as a diagnostic. The key addition is cluster-aware uncertainty for the full within-line position distribution, rather than only a binary first-token count or omission range.

IT2a is a sensitivity witness, not an independent manuscript. Report the shared-folio intersection separately and do not treat two transcription witnesses as independent samples.

## Mandatory controls and interpretation constraints

1. Preserve the frozen ZL3b and IT2a source hashes and report parser/tokenization exclusions.
2. Keep Currier-unknown folios separate; do not infer missing A/B labels.
3. Stratify or adjust for section and log line length according to the existing preregistered protocol; show all prespecified strata.
4. Use matched control tokens selected without consulting their positional profiles. Existing EXP-596/597 controls are useful context but are not perfectly matched and cannot substitute for the new frozen control-selection manifest.
5. Exclude paragraph-initial/final lines only as a prespecified sensitivity; use actual IVTFF paragraph markers, not @/+/* locators.
6. Treat any positive result as a dialect-conditioned positional distribution only. It does not establish a lexical meaning, grammatical function, language, or decipherment.

## Stop condition

Before assigning an EXP ID, implement the analysis against the shared lossless parser, add tests for line boundaries, token indexing, unknown Currier labels, folio resampling, and missing/duplicate folio identifiers, then run on the pinned sources. Preserve all prior EXP outputs unchanged.
