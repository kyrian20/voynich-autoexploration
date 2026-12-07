# Blind Latin/Italian boundary recovery — results (2026-12-07)

Category: direct recovery controls; no EXP ID. Protocol frozen before evaluation in commit `c77f3e6f934a25cec5a97504716f535d7be273fe`. Code: [runner](../../scripts/2026-12-07-boundary-recovery-controls.cjs), Git blob `a3cd875497e1026aaf1b81c202d362e48366be53`. Recalculated on the GitHub-fetched file contents in the JavaScript V8 tool runtime after correcting the runner's classification function. The committed Node.js runner passes `node --check`. Source blobs matched the protocol's pinned IDs.

## Results

Each run uses the first 500 body lines for a word dictionary and the next 500 for held-out pairs. "Unique" means the original boundary is the sole split whose two parts both occur in the training dictionary.

| Corpus | Dictionary | Held-out pairs | Unique exact | Ambiguous with true cut | Wrong unique | Wrong multiple | No candidate | Unique / all pairs | Unique / pairs with true cut |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Latin, Caesar | 1,855 | 3,740 | 1,651 | 14 | 3 | 0 | 2,072 | 44.14% | 99.16% |
| Italian, Dante | 1,026 | 2,115 | 966 | 70 | 6 | 0 | 1,073 | 45.67% | 93.24% |

The known-key Caesar pipeline control (encrypt joined test pairs by +7, then decrypt by the fixed −7 before checking splits) returned the same category counts exactly in both corpora. This verifies reversible handling in the pipeline; it is not unknown-key recovery.

## Limits and next step

The test recovers only a two-token boundary when both words are already in the training vocabulary. It does not reconstruct punctuation, unseen words, full text, or any Voynich reading. About 55% of held-out pairs in each corpus had no candidate split under the training dictionary, so a high conditional rate among pairs with a recoverable true cut must not be presented as general recovery accuracy. Latin prose and Italian verse also differ in vocabulary and line geometry. No Voynich tokens were evaluated.

Next: extend the same frozen scoring rule to a held-out, joined plaintext transformed with an unknown reversible key, keeping calibration and evaluation records disjoint; report abstentions and wrong outputs.