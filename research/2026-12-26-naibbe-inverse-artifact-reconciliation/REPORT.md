# Naibbe inverse artifact reconciliation — 2026-12-26

**Category:** audit/reconciliation only. No EXP number; no new experiment is claimed.

## Repository state checked first
- `master` HEAD before this note: `df64b256c36885024c8c0967ebc0850d9551f219`.
- Latest workflow run: [Voynich Check #1919, run 51922107154](https://github.com/kyrian20/voynich-autoexploration/actions/runs/51922107154), completed `success` on that exact HEAD.
- Job `check`: 123 substantive steps completed; artifacts were uploaded. This is repository validation, not a Naibbe scientific run.

## Recovered Naibbe artifacts

### 1. Line-level inverse against ZL3b
- Run [51747845824](https://github.com/kyrian20/voynich-autoexploration/actions/runs/51747845824), completed `success`; commit `94c9d4671f7c601199311025c6a64668d08ee715`.
- Artifact `naibbe-line-inverse-pilot`, ID `17833429486`, archive digest `sha256:798bcdae5670abc763b09b99c01ab8e1d7e7088266a7dd4c9a9cafccb70d95f3`.
- Recovered JSON: 40 P0 lines, 1,546 EVA glyph characters; 22 lines had at least one complete inverse path and 18 had none. The inverse candidate inventory had 24,239 token types, of which 99 were ambiguous.
- The decoder was not fully separator-blind: the audit found it splits on surviving ciphertext spaces after the respacing function. It also did not track the deck permutation/state. The outputs are candidate strings, not translations.

### 2. Emittable-token / dead-end localization audit
- Run [51807189332](https://github.com/kyrian20/voynich-autoexploration/actions/runs/51807189332), completed `success`; commit `dabe30ac0c994e5bc989a473953f8820a6ec7afe`.
- Artifact `naibbe-inverse-dead-end-audit`, ID `17856787240`, archive digest `sha256:7eadd1d79d4956ff8242d6325364ce27df1190f013db73de63bf5c6ef6e14dde`.
- On the same 40-line P0 slice: 22 complete paths, 18 no-path lines. The audit distinguishes 24,239 legacy inverse token types from 24,140 types the default ambiguity-rejecting encoder can emit; it excludes 99 ambiguous bigram types and 125 bigram strings colliding with unigrams.
- This is a localization result for the restricted marginal inverse. It is not evidence that the full Naibbe process generated the Voynich.

### 3. Full-state forward/oracle audit
- Run [51840081865](https://github.com/kyrian20/voynich-autoexploration/actions/runs/51840081865), completed `success`; commit `dd29f6a0bf3cdaf75aa8e01a61c8967e6dc26d2e`.
- Artifact `naibbe-full-state-oracle-audit`, ID `17869886304`, archive digest `sha256:512872dc97f28acf4e483a71fd9b5448ad96735a3e976dcdcc5d8174a2898c94`.
- Exact full forward/oracle validation: 52-card deck, 30 Tacitus *Agricola* sections (5,886 letters), 3 seeds. Oracle recovered all 30/30 sections for each seed; mean and maximum candidate count were 1.
- The oracle was supplied the true deck draws. It validates the forward state machine and table inversion, not blind inference. The 30 sections are reused across seeds; repetitions are not independent texts.

## Reconciled interpretation
The strongest defensible conclusion is narrow:
1. The pinned 52-card forward implementation and its table inversion are internally consistent when the true deck draws are supplied.
2. The current blind inverse is materially weaker: it is a marginal-probability path decoder, not a hidden-state deck solver; its line-level application has 18/40 no-path lines in the examined slice and leaks surviving separators.
3. The 78-card Caesar→Virgil blind pilot is a separate configuration. Its earlier uniform mode was found to use lexicographic tie-breaking rather than seeded uniform sampling; do not use that historical “uniform” result as a neutral baseline.
4. No Voynich phrase has been recovered. No reserved folio has been used as a tuning target. The earlier Cicero checkpoint remains untouched and was not repeated.

## Next falsifiable action
Build a separate, versioned **hidden-deck-state blind decoder** on synthetic Latin positive controls before applying it to any Voynich line. It must track deck permutation cycles, deck indices, rejected bigram draws and the safety-fuse fallback; compare a state-aware beam/particle posterior against a marginal candidate-lattice baseline. Freeze code, seeds, train/test split, noise channel and metrics first. Test a new Latin author/work not used in prior fitting; only then perform an Italian replication. Report letter error, glyph-boundary F1, plaintext word-boundary F1 and exact-line recovery separately. Do not edit historical scripts or frozen EXP outputs.

## Source and rights
- Naibbe source pin: `5145f526b52741a6dca14201147f687e62c7162e`; contextual reference: `aaf31b50f549b7f987a9c20e24f420c4656b7432`.
- The vendored source retains its upstream modified MIT notice and required citation. Existing Latin corpora and their source/license receipts must remain attached to any new run.
