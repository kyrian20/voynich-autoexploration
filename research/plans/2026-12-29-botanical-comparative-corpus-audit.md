# Botanical comparative corpus: first-pass audit plan

Date: 2026-12-29
Status: research plan; no taxonomic identifications accepted.

## New lead to audit

A 2026 preprint by Nicolas Turenne is reported to combine statistical modelling, comparative linguistic analysis and AI-assisted study of botanical illustrations, with possible parallels to the Pseudo-Apuleius herbal tradition. This is a lead, not a result we adopt. Before integrating it, obtain the full preprint and record its version, date, data, image sources, licensing, methods, candidate folios, comparison manuscripts, evaluation criteria, and whether any comparisons were held out. Reproduce its claims independently where possible.

Secondary report: https://www.medieval.eu/the-voynich-manuscript-can-artificial-intelligence-solve-the-mystery/

## First comparison families

1. Pseudo-Apuleius tradition: compare layout, plant-part conventions, sequence, and scribal/illustrative transmission; do not assume direct copying.
2. Dioscoridean traditions: distinguish Greek, Latin, and Arabic transmission and individual manuscript witnesses.
3. Circa instans / Salernitan herbals: compare page architecture and textual organisation as well as plant forms.
4. So-called alchemical herbals: compare their distinctive surreal morphology and fixed plant sequence; determine whether similarities are generic or specific.
5. Non-herbal visual traditions: include apparatus, diagrams, alchemical, cosmological, and technical drawings as negative/control corpora. This is essential because some Voynich forms may only look botanical.

## Candidate scoring — keep dimensions separate

For each folio-to-witness comparison, score independently:
- morphology: root, stem, branching, leaf arrangement, margins, venation, flowers, fruits;
- composition: orientation, scale, placement, number of plant parts;
- graphic convention: colour, line style, root exaggeration, geometric features;
- sequence/context: neighbouring illustrations, textual ordering, page layout;
- historical plausibility: witness date, provenance, transmission route.

Each score must include an explanation and uncertainty. Do not sum them into a single probability unless the scoring model is pre-registered and calibrated on known manuscript pairs.

## Observation record schema

Use one row per depicted object or component. Required fields:

`record_id,folio,side,region_id,source_image_url,source_image_version,rights,annotator_id,blind_status,zone,component,root_form,stem_form,branching,leaf_arrangement,leaf_margin,leaf_shape,flower_form,fruit_form,colour,orientation,attached_objects,anomaly,damage_or_uncertainty,free_notes`

Use controlled values plus an explicit "unknown / not visible" value. Never silently treat absence of a visible feature as evidence of biological absence.

## Audit checklist for the Turenne lead

- [ ] Obtain and archive the full preprint and supplementary material.
- [ ] Verify author, version, date, venue/status, and persistent identifier.
- [ ] Identify exact Voynich folios and comparison witnesses.
- [ ] Check if the Pseudo-Apuleius comparison uses independently dated manuscripts.
- [ ] Determine whether the AI system was trained on the same images it later matches.
- [ ] Check for leakage from captions, metadata, or known identifications.
- [ ] Re-run with shuffled labels and unrelated manuscript controls.
- [ ] Separate image-style similarity from botanical identity and textual meaning.
- [ ] Record all failures and non-matches.

## Immediate next action

Acquire the primary preprint and its supplementary data. If unavailable, mark the lead "secondary report only" and do not cite it as direct evidence. Then build a small, rights-cleared reference set of securely dated witnesses for blind comparison.
