# External research audit: Kummervold v2 — 2026-12-27

## Source identity and status

- Per E. Kummervold, “Combinatorial grammar without lexical conservation in the Voynich codex,” arXiv:2612.17262, v2 submitted 2026-12-21 (40 pages: 28 main + 12 supplementary).
- Public version inspected: arXiv v2 / manuscript v1.2 dated 2026-12-10.
- The work is a preprint, not an independently peer-reviewed or independently reproduced result in this repository.
- The paper reports deterministic Python 3.12 scripts and a reproduction bundle with SHA-256 `97f22d3e89e8fffd73cea8f8d06db9fccd1a18c54e88883985fb2435b0cb4f7`. The paper describes an encrypted peer-review archive too. A public source-code repository URL and an explicit reuse licence for the complete code bundle were not verified in this audit; do not copy code or redistribute data until checked.
- The paper names public source families and versions, including ZL/STA1/GC2a transcriptions, CATMuS/HTramance Zenodo corpora, Italian UD v2.17, and Wellcome MS 5262 f.27r (CC BY 4.0). Each source's licence must be checked at the source before reuse.

## What the paper claims (reported, not reproduced here)

1. It clusters 36 whole-stroke signs into 11 functional classes from neighbour distributions and reports 91.9% retained within-word predictability on open pages and 88.1% on a 22-page blind subset.
2. It proposes a 24-link planar transition graph, reporting 98.3% recurring-vocabulary coverage on unseen validation pages and 97.8% on its blind subset.
3. It reports page-layout-associated changes at top headroom, wrapped right margins, alternating left margins and illustration outlines.
4. It reports strong within-line boundary carryover but near-null cross-line carryover, across five hands; for example pooled cross-line 11-class MI Z=+0.07, P=0.443, and blind Z=+0.37.
5. It argues that these patterns are compatible with rule-governed visual composition without lexical conservation, not with a conventional message-preserving cipher.

## Holdout accounting — do not conflate the sets

The paper describes 226 indexed pages: 79 open (52 discovery + 27 validation), 147 held out, of which 22 were evaluated once as a blind aggregate and 125 were kept unopened. Its methods state 0/125 unopened pages accessed. This repository must not access, parse, or use those 125 pages as training, tuning, or exploratory targets. The paper's 22-page blind aggregate is not an independent replication by this project.

## Relevance to our programme

- **Naibbe:** the paper reports Naibbe passes only a subset of its joint structural tests and misses the reported within-line carryover / cross-line reset. This is a useful external challenge, not a result independently reproduced here.
- **F04:** line-internal association is not a mechanism. Test line composition with controls for within-page position, line length, section, hand, and layout; include line-break resets and vertical/folio position. Avoid using the same folios both to define and test the measure.
- **Language vs generator:** the paper's proposed layout-priority process is a competing generative hypothesis. It must be compared against message-preserving ciphers and natural-language controls on matched, independently sourced medieval Latin and Italian texts.
- **Lexical conservation:** its central operational prediction is that functional distinctions in word forms are altered/truncated at physical constraints without sufficient contextual recovery. A fair replication needs predeclared definitions of functional sign classes, boundary events, contextual rescue, and the denominator for eligible edge events.

## Falsifiable replication plan (not yet run)

1. Reproduce the paper's open-set calculations only from its published open-set ledgers/code after verifying source identity, hashes, and reuse rights.
2. Independently implement one narrow test: within-line vs paragraph-internal line-break transition mutual information, with within-page and boundary-type-preserving permutations; report all hands and pooled results.
3. Run matched medieval Latin and Italian controls, plus a line-template-preserving positional null and a synthetic Naibbe control. Freeze the parser, tokenization, boundary eligibility, random seeds, and test statistic before scoring.
4. Keep our own reserved folios sealed. Do not inspect the paper's 125 unopened pages or infer their contents. If the author's sealed holdout is ever opened by its owner, require a timestamped prediction manifest and independent evaluator.
5. Publish nulls and exclusions. Correct for multiple tests; distinguish a statistical generator match from a translation.

## Decision

Integrate this paper as a high-priority external competing model and a source of falsifiable boundary/layout tests. Do not accept its conclusion as established fact, and do not call it a decipherment. No new EXP is assigned: this is a literature/method audit only.
