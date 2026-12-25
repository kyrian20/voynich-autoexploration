# External literature audit: copy-transform preprint and Naibbe (2026-12-25)

## Source
Petr Chunaev, "Unsupervised Copy-Transform Rule Mining for the Voynich Manuscript: Quantitative Comparison with Natural-Language Baselines", arXiv:2612.21159, submitted 2026-12-13.
URL: https://arxiv.org/abs/2612.21159

Status: preprint; not treated as peer-reviewed or independently reproduced here.

## Relevant reported results
- The study compares 20 corpora, including EVA, v101, natural-language corpora, one Naibbe cipher control, and synthetic controls.
- Under unrestricted bigram fits, edited-copy responsibility on held-out material is reported as 34.7% for EVA and 24.5% for v101, versus 1.5–8.9% in eleven natural-language texts.
- The largest share of fitted edited-rule mass is medial in EVA (49.6%) and v101 (48.1%); tested European baselines are end-dominated, while Arabic/Hebrew baselines are beginning-dominated.
- The paper reports that Naibbe shares both broad editing patterns, but differs in response to word-order changes. Surrogate comparisons sometimes match or exceed Naibbe's score gain.
- Copy weight is reported higher at folio ends than starts and lower at both line edges than in line interiors.

## Limitations explicitly acknowledged by the paper
- The objective is an explanation score, not a normalized token likelihood; responsibilities are not calibrated copying-event rates.
- Source-specific window and complexity settings confound pure corpus comparisons; shared-configuration comparisons remain future work.
- The edit family is restricted to one contiguous insertion, deletion, or substitution plus exact copy.
- EVA and v101 are two representations of the same manuscript, not independent historical replications; Curve-Line is derived from EVA.
- Only a limited set of languages/editions and one Naibbe cipher were tested; grille/codebook controls and broader morphology remain untested.
- Complete fresh end-to-end reproduction is not yet verified in the paper's data/code statement.

## Implication for this repository
This is directly relevant to F04 and the Naibbe comparison. It reinforces that local edit/copy structure is not uniquely diagnostic of plaintext language or of Naibbe: Naibbe itself shares broad copy-transform patterns. The discriminating test should therefore emphasize positional composition, line order, vertical dependencies, and matched controls rather than merely counting local edit families.

## Proposed falsifiable follow-up (not an EXP and not executed here)
1. Freeze the paper's reported EVA/v101 target metrics and our canonical LF/LL position convention before analysis.
2. On the same held-out text windows, compare Naibbe, Caesar/Virgil Latin controls, and Voynich under identical tokenization and shared model settings.
3. Preserve the F04 barrier/continuity corrections and negative results.
4. Test line composition and vertical dependence separately, with within-line and position-preserving shuffles.
5. Report edit opportunity denominators and transcription sensitivity; do not infer semantics from fitted edit rules.
6. Treat any overlap between EVA and v101 as representation sensitivity, not independent replication.

No Voynich translation is implied. No EXP number is assigned. No frozen experiment or committed claim is modified.
