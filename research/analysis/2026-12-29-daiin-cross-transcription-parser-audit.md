# 2026-12-29 daiin cross-transcription parser sensitivity audit

Status: AUDIT / NOT A NEW EXPERIMENT / NOT A DECIPHERMENT CLAIM.

## Provenance
- Repository: kyrian20/voynich-autoexploration
- Base commit inspected: b8ef574233d5847ec96011fded57462fa64f24f4
- ZL3b path: data/transcriptions/eva_zl3b.txt
- ZL3b Git blob: 2a4533ab9bdfa85db9bad602d590978953055df1
- IT2a path: data/transcriptions/eva_it2a.txt
- IT2a Git blob: 4d6d3f2537b1f507a257529b49c94af7d6e03446
- Pinned Naibbe version is not used in this audit.
- This is a descriptive transcription-sensitivity check only.

## Why this audit
The latest run #52542138681 published artifact daiin-folio-cluster-sensitivity-2026-12-29. Its ZL3b counts are A: 423 daiin-bearing lines, 60 starting daiin, 104 ending daiin; B: 283 bearing lines, 91 starts, 27 ends. A separate local parser was applied to both source files using lowercase ASCII token runs after stripping IVTFF tags, brace spans, and square-bracket spans.

## Local parser output
| Edition | Class | Folios | Bearing lines | Exact occurrences | Starts | Ends | Start share |
|---|---:|---:|---:|---:|---:|---:|---:|
| IT2a | A | 114 | 433 | 512 | 59 | 106 | 0.1363 |
| IT2a | B | 82 | 285 | 316 | 88 | 24 | 0.3088 |
| IT2a | unknown | 29 | 34 | 37 | 10 | 4 | 0.2941 |
| ZL3b | A | 114 | 423 | 502 | 60 | 104 | 0.1418 |
| ZL3b | B | 82 | 280 | 311 | 91 | 26 | 0.3250 |
| ZL3b | unknown | 30 | 34 | 37 | 10 | 3 | 0.2941 |

## Interpretation
Both editions preserve the direction of the descriptive contrast: daiin-bearing lines start with exact daiin more often in Currier B than in Currier A (IT2a 0.3088 vs 0.1363; ZL3b local parse 0.3250 vs 0.1418). This does NOT establish a translation, a lexical meaning, or a cryptographic mechanism. IT2a and ZL3b are alternative transcriptions of the same manuscript and are not independent samples.

## Parser discrepancy — unresolved
The local ZL3b parser does not exactly reproduce the existing artifact: the artifact reports B 83 folios, 283 bearing lines, 314 occurrences, 91 starts, and 27 ends; the local parser reports B 82 folios, 280 bearing lines, 311 occurrences, 91 starts, and 26 ends. Therefore the IT2a numbers are provisional descriptive sensitivity figures, not a fully validated replication. The parser must be reconciled against the artifact's original script before any inferential comparison or EXP registration.

## Decision / next action
1. Do not count this as an EXP.
2. Recover the exact source script and reproduce the ZL3b artifact byte-for-byte / count-for-count first.
3. Only then run the same parser on IT2a and report edition sensitivity with matched parsing.
4. Keep Currier A/B assignments and unknown labels explicit; do not treat transcription editions as independent manuscripts.
