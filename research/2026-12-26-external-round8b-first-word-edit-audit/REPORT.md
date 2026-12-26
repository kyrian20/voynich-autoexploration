# External audit: Round 8B first-word-edit test

Date checked: 2026-12-26
Type: external-method audit; NOT a Voynich experiment and NOT an EXP number.

## Source and reported result

Alex Bouchard, `alxbouchard/voynich-research`, Round 8 bis, dated 2026-12-20:
- Summary: https://github.com/alxbouchard/voynich-research/blob/main/research/2026-12-20-round-8b/SUMMARY_EN.md
- Methods: https://github.com/alxbouchard/voynich-research/blob/main/research/2026-12-20-round-8b/METHODS_EN.md

The author reports a prospective retest on 800 newly simulated books (200 matched sets per procedure):
- first-word edit: 198/200 detected;
- separately chosen preceding word: 0/200 flags;
- recurring three-word formula: 0/200 flags;
- last-word edit: 0/200 flags.

The prior cutoff had produced 13 false alarms in the preceding-word control and 12 in the recurring-formula control. The revised cutoff was frozen before labels were opened, but was selected using the earlier 800-book development sample. The report states that no historical passages were used as simulated test books.

Application to 43 previously inventoried Currier B passage pairs (17 bifolios, seven quires) yielded scores -0.008417508418 (ZL3b-n) and +0.003703703704 (IT2a-n). Both were outside the simulated first-word-edit central ranges and inside the ranges for the separately chosen preceding-word and recurring-formula controls. The report therefore rejects this specific first-word-edit procedure at the tested rate, but cannot distinguish the two compatible alternatives.

## Critical limitations

1. The 43 pairs are dependent and previously inventoried, not 43 independent replications.
2. ZL3b-n and IT2a-n are two transcriptions of the same manuscript, not independent manuscripts.
3. The simulation's two middle control procedures share much of their construction.
4. Zero false alarms in 200 controls still has a nonzero upper confidence bound (the report gives 1.88% at 95% Wilson).
5. The authors explicitly state that internal agents shared one machine and account; this is not an independent institutional blind challenge.
6. This result concerns one specific repeated-passage copying procedure. It neither identifies the language nor recovers any word meaning.

## Relevance to our programme

This is a useful falsification target for F04/copying hypotheses, not direct evidence about Naibbe deck inversion. It supports keeping the following distinct:
- line-internal composition and vertical dependencies;
- repeated-passage copying procedures;
- hidden deck-state reconstruction for Naibbe.

Do not infer that a failed first-word-edit model validates Naibbe or any alternative. Preserve prior negative results. Do not tune against the 43 pairs.

## Reproducibility path

The external authors publish offline commands:
```sh
python3 -I -B test_study.py -q
python3 -I -B replay.py
python3 -I -B audit_result.py
```
A full numerical replay is documented as:
```sh
python3 -I -B replay.py --full --workers 3
```
Their methods page says the standalone kit checks the original transcription SHA-256 values when the unchanged ZL3b-n and IT2a-n inputs are supplied. We have not independently executed that external kit in this audit, so these are documented commands, not our reproduced results.

## Decision / next action

Keep this as an external audit only. The next local experiment should remain the synthetic Latin hidden-deck-state Naibbe decoder, with deck permutation, index, reshuffle, rejected bigram draws and safety-fuse fallback represented explicitly. Compare a state-aware beam/particle posterior against the marginal baseline. Freeze code, split, noise process, seeds and letter/glyph-boundary/word-boundary metrics before running a new author holdout. Do not touch Cicero or reserved Voynich folios for tuning.

## Evidence sequence

The external methods page lists:
- prior control stop: commit `3628672`;
- revised cutoff/protocol and masked plan: `9c8573d`;
- masked predictions: `d879a40`;
- opened labels and digests: `affa254`;
- historical application: `837b2b3`.

No experiment count increment is claimed here.
