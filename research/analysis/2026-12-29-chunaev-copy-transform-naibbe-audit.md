# External paper audit — Chunaev copy-transform and Naibbe control

Date: 2026-12-29
Status: literature audit / hypothesis update only; **not an experiment** and not a decipherment claim.

## Source
Petr Chunaev, “Unsupervised Copy-Transform Rule Mining for the Voynich Manuscript: Quantitative Comparison with Natural-Language Baselines,” arXiv:2612.21159, submitted 2026-12-13.
https://arxiv.org/abs/2612.21159

The preprint compares 20 corpora, including EVA, v101, natural-language controls, a Timm generator, and a Naibbe ciphertext control. The Naibbe control is the reference implementation's encryption of respaced Latin2 plaintext (Pliny, *Naturalis Historia*, Book XVI), with 34,764 tokens.

## Findings reported by the preprint
- Naibbe shares two selected copy-transform features with the Voynich data: substantial edited-copy mass and a concentration of edits in medial positions.
- Reported edited-copy mass for Naibbe is 0.309 (bigram background) and 0.300 (trigram background).
- At the selected unrestricted settings, 42/199 token shuffles, 35/199 block shuffles, and 128/199 token-Markov surrogate draws matched or exceeded Naibbe's bigram score gain. For unrestricted EVA, v101, and Timm, the corresponding reported counts were zero.
- Under segment-restricted fits, most block shuffles reached the Voynich gain. The paper explicitly says these counts do not directly test corpus differences or distinguish every cipher from copying mechanisms.

## Methodological cautions stated by the authors
- The objective is a target-conditioned explanation score, not a normalized token likelihood; fitted responsibilities are not calibrated copying-event rates.
- The model allows only one contiguous insertion, deletion, or substitution (plus exact copy); multi-site edits are outside the rule family.
- Only unrestricted EVA and v101 receive parameter bootstrap; intervals omit uncertainty from initial rule discovery.
- Long-corpus windows may cross folio and paragraph boundaries; independence of the chronological holdout from configuration selection on the uncapped source is not established.
- Source-specific choices of window and distance parameters confound pure source comparisons. A shared-configuration comparison remains future work.
- EVA and v101 are two transcriptions of one manuscript, not independent replications.

## Consequence for our program
1. Do not treat medial copy-transform edits or edited-copy mass as evidence of plaintext or as a unique fingerprint of a scribal copy process: the Naibbe Latin ciphertext control also exhibits them.
2. Keep the existing Naibbe inverse pilot separate from this copy-transform scoring family. A positive inverse result on synthetic ciphertext does not identify the Voynich mechanism.
3. Next falsifiable comparison: rerun the same copy-transform scorer on the pinned Naibbe control and independent Latin/Italian works with one shared parameter configuration, identical token caps, and a preregistered split; then compare against manuscript holdout only after the method is frozen.
4. Retain the existing requirement that a cipher candidate must jointly reproduce line, folio, positional, token, and boundary constraints. This paper's selected copy-transform features alone are insufficient.

## Relation to our F04 audit
Our current exploratory F04 result remains limited to length covariance: within-line observed covariance 0.130386 (26,494 pairs; constrained permutation p=0.000200), vertical consecutive-locus covariance 0.043473 (3,605 pairs; p=0.062388). This is not a matched positional null and does not establish a language or decipherment. Do not merge this statistic with Chunaev's different copy-transform measure.

## Classification
- Source type: arXiv preprint, not independently peer-reviewed evidence in this audit.
- This note records claims and caveats from the preprint; no code, source data, or Voynich holdout was rerun.
- Experiment count increment: **0**.
