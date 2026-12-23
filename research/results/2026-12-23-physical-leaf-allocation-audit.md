# Physical-leaf allocation audit of run 51371446105

Date: 2026-12-23
Repository: kyrian20/voynich-autoexploration
Audited commit: 3753c73cbe7acd6f033b1ccd8c56571f9eea5142
Run: https://github.com/kyrian20/voynich-autoexploration/actions/runs/51371446105

## Scope

Read-only audit of three artifacts from the completed GitHub Actions run. No EXP source, frozen prediction, transcription, or historical result was modified. This is an audit, not a new scientific EXP and not a model score.

## Inputs and hashes

- `prospective-leaf-holdout.json`, artifact 17679540719; SHA-256 `6ace9f2e2f77a988511e71834694a9d9c25d541a6ba3c29d52f22c9f5b875641`.
- `library-exp624-joint-strata.json`, artifact 17679595679; SHA-256 `410fe3c2947e0067273fb122fef0f3c8cfaf6d8dfc2640b2ee8ab71f8f0dca0b`.
- `exp607-physical-leaf-holdout.json`, artifact 17677992703; SHA-256 `de262cd7696e02cfbb095d7b0766034ea1606ffc3b4492368e780f45f2a49e5c`.

## Reproduction checks

1. Prospective split has 92 eligible physical leaves: train 62, development 14, test 16. Pairwise intersections are all zero and the union is exactly 92.
2. The allocation explicitly says this is **not a historically untouched holdout**; previous analyses inspected these leaves. It cannot be described as independent blind validation.
3. EXP-624 provides eight deterministic joint A/B/unclassified allocations (seeds 624010, 631929, 639848, 647767, 655686, 663605, 671524, 679443). Recomputed set intersections show zero train/test overlap within each stratum and zero cross-stratum train/test leaf leakage in all eight allocations.
4. EXP-624 status is `ALLOCATION_ONLY_BLOCKED_FOR_SCIENTIFIC_SCORING`; `historical_model_executed=false` and `metrics_rehabilitated=false`. These allocations are not evidence of predictive performance.
5. EXP-607 historical page-side split is `INVALID_FOR_CLAIM_PHYSICAL_LEAF_HOLDOUT_ONLY`. For ZL3b, 28 of 30 test physical leaves also occur in training; only 2 are unseen. For IT2a, 27 of 30 are exposed; only 3 unseen. No predictive scores or null controls were rerun, and related transcriptions are not independent replications.

## Conclusion

The new joint allocation machinery correctly prevents physical-leaf leakage in its eight allocation-only splits. However, the proposed 70/15/15 partition is only prospective relative to a new protocol, not historically untouched. The old EXP-607 page-side gains cannot be cited as physical-leaf-held-out evidence. No scientific scoring has yet been run on the new joint splits.

## Next action

Freeze a single primary endpoint, eligible locus policy (including IVTFF/high-ASCII and opaque-sign handling), and null controls before scoring any development partition. Keep the 16-leaf test partition sealed. Do not tune against it. First verify external corpus identity/licence and reproduce the new copy-transform model only as a comparator, not as a translation method. A physically independent leaf split is still not an independent manuscript replication.
