# Rozanova–Temerev space-sensitivity: first execution (upstream parser)
**Date:** 2026-12-25  
**Run:** https://github.com/kyrian20/voynich-autoexploration/actions/runs/51842340459  
**Repository commit:** `de7a66fd7eabc02f4370b05275dcd6a38cbe822a`  
**Upstream archive commit:** `956a7c4fc39981f4d116fa3f4edfccce6d065571`  
**Artifact:** `rozanova-temerev-space-sensitivity`, ID `17871215405`, digest `sha256:fd6c36ec3a2d9a6293a18ed743da8e111f1f33bcd36e7d486c04b0c2a5270aa0`  
**Output JSON SHA-256:** `9b97dddec6e604fbc297e2ec904f66294703438c9e40378e3f66ba549bab8f6d`  
**Environment:** Python 3.12.16; NumPy 2.5.5; pandas 3.1.2; matplotlib 3.11.2; archive requirements installed.

## Run status

<badge>SUCCESS — exact upstream script</badge>

The pinned `reproduce_space_sensitivity.py` completed with its default 50 randomizations. All steps, including source hashing and artifact upload, succeeded.

## Main reported values (provisional until parser sensitivity run)

- 3,950 usable paragraph lines; 180 skipped.
- 166,280 EVA characters; 28,797 separators.
- Leave-one-quire-out prediction of separator presence from flanking glyph pairs: **71.85%** of baseline uncertainty explained; **AUC 0.97995**; positive in all 16 quire folds.
- At BPE k=32, observed-boundary gap = **1.1023**, erased = 1.1149, uniform-random median = 1.247, length-permuted median = 1.220.
- At k=64, observed = **1.0492**, erased = 1.0721, uniform-random median = 1.241, length-permuted median = 1.271.
- With spaces erased and BPE k=64, learned units crossed certain separators **2.50%** of the time and uncertain separators **20.30%**. At k=32: 1.54% vs 14.98%; at k=128: 3.37% vs 26.38%.
- At k=64, crossing controls: Latin 15.52%, deterministic verbose 12.36%, homophonic verbose 3.75%.

## Interpretation

1. **Certain and uncertain separators behave differently.** The learned units cross the uncertain class far more often than the certain class in every reported BPE scale.
2. **The flanking glyph pair predicts the presence of a separator strongly out of quire.** This is a genuine reproducible association in this transcription and parser.
3. **Neither result is a decipherment or proof of linguistic word boundaries.** The boundary prediction can arise from script-level positional constraints; BPE crossing is a property of the chosen unit learner and transcription.
4. **Do not accept these values as the final replication yet.** The archive's `strip_markup()` removes `<->` and `<~>` without preserving their IVTFF word-space semantics. The official IVTFF 2.0.2 specification says both markers imply a word space. A paired run now compares exact upstream parsing with a specification-compliant parser that preserves those spaces.

## Next action

Finish the paired 50-randomization run, compare the two JSON outputs and determine which headline effects survive the IVTFF-compliant treatment of drawing-interrupted spaces. No parameters are to be tuned on the Voynich text.
