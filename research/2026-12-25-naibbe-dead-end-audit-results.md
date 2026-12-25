# Naibbe inverse dead-end audit — result interpretation (2026-12-25)

## Verified execution
- Workflow: Naibbe inverse dead-end localization audit, run #3.
- Run ID: 51790298266; conclusion: success.
- Branch: research/naibbe-dead-end-audit-20261225.
- Executed commit: fd6b7a66980f3269d2c8dda5f56e576f1110e963.
- Artifact ID: 17850383099; GitHub artifact digest: sha256:6019332b66f6daeee808a6fee281fb52be76c1fb691c3879d6e88203eb709418.
- Downloaded ZIP contents: result.json, rerun.json, hashes.txt. result.json and rerun.json are byte-identical.
- result.json SHA-256: 96e4b3b5093f74e47920311ea7f649919818a6ed612b51bdc77ef062c8f9a2eb.
- Script SHA-256: a9517f7355e5862f38c1ac8f8b5f6003aa34c7d2efd507978a3eba2ba620352c.

## Result
- 40 P0 lines examined; 22 have at least one complete path and 18 have none.
- Legacy inventory: 24,239 token types.
- Encryptor-emittable inventory: 24,140 token types.
- Excluded 99 ambiguous bigram token types and 125 bigram tokens colliding with unigrams.
- Despite this stricter inventory, coverage remains 22/40, exactly the same as run #2 (0bfb47ebc1641668549475d21b94cbb6fcb188c2).
- Across the 18 failures, mean furthest-reachable fraction is 0.554 (median 0.545); two lines have zero reachable prefix. Mean unmatched suffix length is 15.94 characters (median 14.5). Six suffixes have no non-empty prefix matching any emittable inventory token.

## Interpretation and limitations
This is a useful negative: removing impossible bigram emissions and unigram collisions does not explain the 18 dead ends. The unchanged 22/40 coverage makes those collisions an insufficient explanation for the failures.
It does NOT establish a causal reason for any unmatched suffix. The audit still uses an aggregate emission inventory/probability approximation and does not track the sequential deck permutation, draw index, or reshuffle state. It is not a full stateful Naibbe inverse and is not evidence that Naibbe generated the Voynich.
The 40-line sample and parser are unchanged from the frozen pilot; no EVA normalization, substitutions, ligature repairs, or retrospective tuning were applied.

## Next falsifiable action
Do not repeat this inventory-only audit. Build a known-plaintext synthetic control from the pinned upstream Naibbe v2 encryptor, with recorded seed and full deck-state trace. Strip all separators and test a stateful inverse against the known plaintext. Report exact letters, token boundaries, respacing/words, and full-path coverage separately. Train on Caesar only and hold out a distinct Latin author/work. Only after that control works should the same decoder be applied to reserved Voynich folios. Preserve the current negative result.
