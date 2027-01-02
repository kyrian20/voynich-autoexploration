# Independent replication protocol: Voynich bifolia / singulion structure
Date: 2027-01-01
Status: preregistration only; no new corpus result is claimed.

## Motivation and source
Layfield & Davis, "Singulion Structure and the Voynich Manuscript", Digital Medievalist 19 (2026), online 2026-07-10, https://journals.openedition.org/digitalmedievalist/2331 (text CC BY 4.0; imported figures may have separate terms).

The paper argues that the extant Voynich bifolia may have been written/decorated as individual four-page units and subsequently mis-nested. It reports that most extant bifolia have one scribal hand (with exceptions 57|66 and 85|86), and gives examples of illustration/stain continuity across conjoint leaves. It also compares LSA similarities of confoliate, facing, and conjoint pages and explores permutations for quires 13 and 20.

## Independent question
Does the codicological relation "conjoint" predict text-structural or visual continuity beyond what is explained by scribe, section, Currier variety, text density, and page/folio position?

This protocol does not assume that singulion ordering is correct and does not infer semantic content.

## Units and immutable relations
- Primary resampling and holdout unit: physical bifolium (both leaves / four page sides), never an individual page.
- Keep confoliate and conjoint relations immutable as defined by the collation evidence.
- Treat current facing relations as mutable under any proposed reordering.
- Exclude missing leaves and uncertain conjoint assignments from confirmatory tests; list them separately.
- Never count two sides of the same bifolium as independent observations.

## Pre-registered outcomes
1. Textual: similarity of conjoint page pairs versus confoliate pairs, using (a) token-frequency cosine and (b) a separately specified character/glyph n-gram measure. Report raw and length-normalized results.
2. Spatial/codicological: independently measured continuation of line/block geometry and illustration strokes across known conjoint pairs. No text inferred from images.
3. Negative controls: non-conjoint pages matched on section, hand, Currier A/B, token count, line count, and position; random pairings constrained within the same section.
4. Latin controls: Aberdeen Bestiary and Speculum Humanae Salvationis using their known conjoint/facing relations and equivalent text-block sizes.
5. Naibbe controls: generate ciphertext with the pinned Naibbe v2 forward source, preserving known plaintext-to-page assignment, then test whether the same conjoint/facing statistic can spuriously signal bifolium continuity.

## Confounds and safeguards
- Stratify or condition on scribal hand, section, Currier variety, token count, text-block length, line position, and density.
- The 2026 paper reports that 50 of 52 extant bifolia were written by a single hand, with exceptions 57|66 and 85|86; verify this crosswalk before use rather than hard-coding it as ground truth.
- Do not use EVA and v101 as independent samples. Treat transcription versions as sensitivity analyses over the same physical loci.
- Keep all folios from a held-out bifolium outside model fitting, threshold selection, and feature selection.
- Do not optimize the ordering and then evaluate it on the same pairwise similarities. If ordering search is evaluated, use a nested split or a permutation null that repeats the entire search.
- Report all tested permutations and multiplicity correction; distinguish a best-scoring ordering from evidence that it is historically correct.
- LSA trained and evaluated on the same corpus is descriptive internal-structure analysis, not out-of-sample semantic validation. Include a leave-bifolium-out vocabulary/model sensitivity analysis.
- Do not use the 125 sealed pages from Kummervold or claim access to any blind test.

## Falsification criteria
The singulion continuity claim is weakened if conjoint similarity/continuity does not exceed matched non-conjoint controls after hand/section/Currier/length controls, or if Latin/Naibbe controls show comparable apparent effects under the same pipeline.
A proposed reordered sequence is not supported if its advantage disappears under nested evaluation, multiplicity correction, or held-out bifolia.

## Reproducibility record required before execution
Record exact IVTFF/ZL version and SHA-256, page-to-bifolium crosswalk and provenance, image/IIIF identifiers and permitted-use terms, Latin corpus editions/licences, Naibbe source commit and table hash, code commit, random seeds, predeclared feature definitions, all exclusions, and per-bifolium results with SHA-256.
