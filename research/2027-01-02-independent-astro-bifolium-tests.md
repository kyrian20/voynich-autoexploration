# Independent prospective tests: planetary claim and bifolium order

Date: 2027-01-02
Status: preregistration only. No experiment executed, no EXP number assigned.
Base: master @ 4490aa8542bd8ff8b13792109a7a96ceb51c9ee0
Sources are public and listed below. No frozen EXP script or result is modified.

## A. Independent audit of the Blackburn planetary/astrological claims

### Public claim under test
The 1 January 2027 update at https://voynichmanuscriptdecoded.com/updates/index.html reports that f10v was prospectively predicted to open with Jupiter at its first station, to show Pisces 34 / Virgo 16 at the horizon, and to hand over to Saturn in paragraph 2. The page reports 19/19 for each component. It also reports that 318 shifted station-date controls were tested, with 12 matching all 19 years on timing alone and two remaining after adding the stellar pair.

This is a self-reported prospective result, not an independently reproduced decipherment. The remaining two shifted dates are an important residual ambiguity, not a result to omit.

### Inputs that must be frozen and archived before replication
1. Exact glyph-to-planet and glyph-to-gate key, including version, hash, and all manual adjudication.
2. Exact paragraph boundaries and the mapping from glyph sequence to elapsed treatment days.
3. Definitions and boundaries for all 36 stellar groups, including the labels Pisces 34 / Virgo 16 and the 15-group horizon window.
4. The complete 19-year list and the rationale for choosing it. The public f10v prediction lists 1402, 1403, 1404, 1405, 1416, 1417, 1418, 1441, 1442, 1443, 1444, 1455, 1456, 1457, 1483, 1484, 1485, 1486, 1487.
5. Exact station, solar-gate, horizon, viable-start, short-arc, buffer, Julian-calendar and time-zone definitions.
6. Raw ephemeris data, software/version/settings and hashes. The independent replication must use a separately implemented and pinned ephemeris pipeline, not the author's app output.

### Frozen analysis
- First reproduce f10v from archived inputs without changing thresholds or exceptions.
- Report both the selected 19-year score and every year in 1402–1487.
- Enumerate and publish all outcomes for the complete -180..+180 day shift family, using the original exclusion and scoring rule.
- Correct for the complete tested family: planets, gates, stellar pairs, date shifts, paragraph boundaries and folios. If the original search family cannot be reconstructed, label the 19/19 as exploratory; do not attach a calibrated p-value.
- Run negative controls: shuffled glyph-to-planet mappings, alternative folio/paragraph assignments, random date anchors, and equal-width windows.
- Freeze further folio/year holdouts before inspecting them. No post-hoc exceptions or new buffers.
- Report astronomical fit separately from semantic/anatomical interpretation.

### Acceptance
An independent reproduction must reproduce the published result from archived inputs and then predict untouched folios/years under the same frozen key and rules, outperforming the full corrected control family. Any failed prediction is retained. Astronomical regularity alone does not establish that the text describes a medical instruction.

### Current missing inputs
The public page points to a Google Drive data folder but this repository has not yet archived and hashed the full workbook, ephemeris inputs, app implementation, key, paragraph/day tables, and star-group definitions. No independent reproduction is claimed.

## B. Long-range dependence under the singulion/bifolium hypothesis

### New codicological source
Colin Layfield and Lisa Fagin Davis, “Singulion Structure and the Voynich Manuscript”, Digital Medievalist 19 (2026), online 10 July 2026:
- https://journals.openedition.org/digitalmedievalist/2331
- https://ic.unicamp.br/~stolfi/voynich/docs/2026-layfield-davis-2331.pdf

The authors argue that the extant bifolia may have been written/decorated individually and later nested in an incorrect sequence, rather than originally composed in the current quire order. They cite cross-gutter illustration continuity and scribal organization by bifolium; they report that 50 of 52 extant bifolia have one hand across all four pages, with two exceptions (57|66 and 85|86). This is a published hypothesis, not accepted ground truth.

### Required amendment to the long-range-memory experiment
The existing long-range protocol already requires physical-leaf holdouts. The singulion proposal means current facing-page adjacency and current quire sequence must not be assumed to represent intended textual order.

1. Build a codicological crosswalk for all extant bifolia: conjoint folios, current quire position, facing relation, hand, section, cross-gutter illustration evidence, pigment offsets, water-stain continuity, and missing-leaf uncertainty.
2. Keep immutable physical pairings separate from any hypothesized original order.
3. Reconstruct candidate orderings using only preregistered physical evidence first. Do not infer order from the same lexical/semantic statistics later used to validate continuity.
4. Run long-range recurrence under at least three orderings: current bound order, independently supported bifolium/singulion order, and randomized order constrained by codicological facts.
5. Hold out entire physical bifolia, not pages, lines, or recto/verso fragments. EVA and v101 remain alternative transcriptions of one manuscript, not independent samples.
6. Compare against pinned Naibbe and natural Latin controls under identical line/paragraph geometry. Respect that Naibbe removes original plaintext spaces and resets its deck per encoded line.
7. Report whether any long-range effect survives order uncertainty, hand/Currier stratification, and physical-bifolium holdout.

### Decision rule
A memory effect is robust only if it survives physical-bifolium holdout and independently justified order alternatives, and is not driven by one or two bifolia. If it appears only in current bound order, report it as order-sensitive. A positive statistical result is evidence about a generative mechanism, not a decipherment.

## Reproducibility and boundaries
Record exact source versions, licenses, commands, seeds, input/output SHA-256, full results, exclusions and failed runs. No new EXP number until the historical registry is reconciled. Do not use sealed pages or claim access to blind-test material. No semantic reading is produced by this protocol.

## References
- Layfield & Davis (2026), Digital Medievalist 19, CC BY 4.0 for text: https://journals.openedition.org/digitalmedievalist/2331
- Yale Beinecke MS 408 access and description: https://beinecke.library.yale.edu/beinecke/collections/beinecke-cipher-voynich-manuscript
- Blackburn update, 1 January 2027: https://voynichmanuscriptdecoded.com/updates/index.html
