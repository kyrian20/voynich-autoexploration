# External evidence audit — 2026-12-29 (Kummervold, Bouchard Round 8B, Averyanov update)

## Scope
This is a literature and protocol audit, not a new Voynich experiment. No EXP number is assigned and no frozen experiment is modified.

## New public material checked on 2026-12-29

### Kummervold, arXiv:2612.17262 (10 Dec 2026)
Preprint title: *Combinatorial grammar without lexical conservation in the Voynich codex*.
Abstract claims a locked partition with 125/226 indexed pages unopened; an 11-class sign reduction; a 24-link planar transition topology; and boundary-conditioned overwriting/truncation of word-distinguishing slots. It interprets the writing as rule-governed visual composition rather than preservation of encoded lexical content.
Source: https://arxiv.org/abs/2612.17262
Current evidence status: author-reported preprint claims, not independently replicated here. The abstract alone is insufficient to validate the claimed holdout, topology, or causal interpretation. Required audit: inspect versioned supplementary code/data, verify deterministic page split and timestamped freeze, inspect all exclusion/normalization decisions, test alternative transcription policies, and compare against matched medieval manuscript layouts (not only Latin word counts). A 55.3% unopened partition is meaningful only if no page-level, bifolio, quire, scribal-hand, or shared-layout leakage crosses the split.

### Bouchard, Round 8B (20 Dec 2026)
The published method describes a prospective re-evaluation after an initial cutoff failed its control criteria. The revised threshold was frozen before 800 masked predictions; 200 matched sets were used, with four arms. It reports 198/200 first-word-edit detections and zero flags in each of three comparator arms. The historical comparison uses 43 previously inventoried repeated-triple pairs across 17 bifolios and seven quires, and rejects this particular first-word-edit setting while being unable to distinguish a separate preceding word from a recurring formula.
Source: https://github.com/alxbouchard/voynich-research/blob/main/research/2026-12-20-round-8b/METHODS_EN.md
Source bundle SHA-256 (as declared by its source README): b119ea30dfc99362b1d874e8c9e6b4fad1bfd97209e9e3cf44db1bf29e21724b
Limitations explicitly stated by authors: internal agents share one machine/account; no external institution authored the blind challenge; 43 historical pairs are dependent and pre-inventoried; the test only addresses the specific first-word-edit operation. Do not generalize its rejection to all copying, all cipher models, or semantic content.

### Averyanov, Voynich Studies update 29 Dec 2026
The public page now states that Paper I claims a Naibbe-class verbose-table procedure plus workshop scribal habits, while plaintext remains undecided. The same page retains its earlier negative checks: 122 measures did not distinguish its model from a letter-level Markov text; its quimqu generator described held-out pages better in one comparison; and an honest decoder recovered 81% of letters even with the true key. The 29 Dec update adds a ring/bleeding parallel and explicitly says no Voynich word is read.
Source: https://voynich.site/?lang=en
Interpretation: this is a live, evolving hypothesis with important self-reported failures; the latest headline must not be read as a solved cipher. Our Naibbe priority remains falsifiable reproduction, not adoption.

## Consequences for our project
1. Keep three questions separate: (a) whether a generation procedure can mimic selected statistics; (b) whether the Voynich preserves a stable linguistic plaintext; (c) whether any plaintext can be read independently. Success on (a) does not establish (b) or (c).
2. A Naibbe model must pass simultaneous constraints, including glyph position, line composition, between-line dependence, long-range recurrence, and boundary effects. A good match on word-internal copying alone is insufficient.
3. For any external blind/holdout claim, audit split units at physical-sheet/bifolio/quire/hand levels and confirm the frozen prediction digest predates access to held-out outcomes.
4. Bouchard Round 8B's result can be used as an external constraint on one specific copying operation, but not as a global verdict on copying or ciphering.
5. Kummervold's proposed two-dimensional overwrite mechanism deserves a matched-layout falsification test. The negative control must preserve page geometry, line wraps, illustration occupancy, and scribal segmentation while removing the hypothesized sign-routing rule.

## Next concrete test (not yet run)
Before implementing another generative model, define a matched-layout benchmark:
- Units: physical bifolio/leaf clusters, not randomly split lines.
- Inputs: manuscript line geometry and illustration occupancy; medieval Latin/Italian page-layout controls with provenance/licence pinned.
- Models: (i) current Naibbe baseline, (ii) layout-conditioned overwrite model, (iii) matched-layout null with no lexical conservation, (iv) natural text with normal line wrapping.
- Metrics frozen in advance: within-word recoverability, line-edge glyph distribution, next-line dependence, cross-line word-pair recurrence, vocabulary growth, and held-out page-level likelihood/calibration.
- Report each metric separately; do not combine into a single score without a calibrated null.
- Keep a physically disjoint folio/bifolio holdout untouched until predictions and hashes are committed.

## Status
No new experiment counted. No manuscript plaintext recovered. This audit is an integration note; the next computational step requires the supplementary files and licence/version checks for Kummervold's material and a suitable layout-control corpus.
