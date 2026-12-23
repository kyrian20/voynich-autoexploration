# External method review: copy-transform mining and controls

Date: 2026-12-23

## Scope
Review of Petr Chunaev, *Unsupervised Copy-Transform Rule Mining for the Voynich Manuscript* (arXiv:2612.21159, submitted 2026-12-13), against the repository's existing copy, Naibbe, token-boundary and physical-leaf work. This is a source/method review, not a reproduced experiment and receives no EXP number.

## Source claims requiring replication
The abstract reports elevated held-out edited-copy responsibility in unrestricted EVA/v101, lower or absent separation in a segment-partitioned comparison (EVA only), and similar copy-transform signatures in Naibbe. The paper explicitly says its objective is an explanation score conditioned on the observed target, not a normalized next-token probability. EVA and v101 are two transcriptions of the same codex; agreement is a sensitivity analysis, not independent replication.

## Methodological cautions
1. The fitted copy gate, rule inventory, distance kernel and pruning make the result dependent on candidate-window and complexity choices. Reproduction must pin every setting and compare equal tuning budgets.
2. A held-out target score is not a plaintext recovery score. It cannot identify whether the source is natural language, ciphertext or procedural generation.
3. Naibbe sharing the signal is a direct confound for interpreting copy-transform evidence as proof of scribal autocopy.
4. The reported unrestricted-transcription effect and the weaker segment-partitioned result must remain separate; do not summarize them as a single universal effect.
5. Regional associations with hand/topic and folio position require grouped physical-leaf controls; folio-level resampling alone may not guarantee independent physical units.
6. The paper's own surrogate results show that some simpler generators can match its score. Replication should report the complete surrogate distribution, not only a p-value.

## Repository overlap and decision
The current repository already contains extensive self-copy/generator work, F04 line-boundary controls, Naibbe fixed-digraph transfer, physical-leaf allocation audits, and token-policy sensitivity. A fresh unconstrained copy-transform fit on the same EVA/v101 corpus would be duplicative and vulnerable to tuning leakage. Do not count this review as an experiment.

The Naibbe–Sallust control already archived in `research/results/2026-12-23-naibbe-sallust-space-noise-artifact-review.md` is a simplified fixed-digraph channel, not the full historical state machine. Its poor word segmentation even with oracle letters means letter recovery and lexical recovery must remain separate endpoints.

## Next falsifiable action
Before applying any copy-transform score to Voynich holdouts:
- reproduce the paper's synthetic positive controls and one natural-language control from pinned source revisions;
- train on one work and test on a different work by a different author, with exact corpus identity, license, byte hash and tokenization recorded;
- include full Naibbe at pinned source revision `5145f526b52741a6dca14201147f687e62c7162e`, and retain contextual reference `aaf31b50f549b7f987a9c20e24f420c4656b7432`;
- freeze candidate window, rule grammar, pruning, Markov order, distance kernel and all thresholds before held-out scoring;
- report normalized predictive log loss separately from the paper's explanatory responsibility score;
- evaluate exact letters, glyph boundaries, word boundaries and exact word spans separately;
- split by physical leaf/bifolium where defensible, and preserve the existing EXP records unchanged.

## Provenance
- Paper: https://arxiv.org/abs/2612.21159 (2026-12-13).
- Repository base reviewed: `abb00b9c7fb0da9918936a54929a903bb9ec3132`.
- Related repository protocol: `research/2026-12-06-external-ai-integration.md`.
- Related Naibbe control: `research/results/2026-12-23-naibbe-sallust-space-noise-artifact-review.md`.
- No external code or data copied or executed.
- No Voynich holdout evaluated; no translation inferred.
