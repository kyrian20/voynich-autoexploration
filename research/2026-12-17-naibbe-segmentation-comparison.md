# Naibbe Latin segmentation comparison — 2026-12-17

Exploratory synthetic known-plaintext control only; no Voynich decipherment evidence. Same 200 Caesar paragraphs (32,106 characters), 1,500 Aeneid training lines, random 50/50 unigram/bigram blocking and three predetermined seeds (19, 2706, 20261216). The character decoder is held fixed across these comparisons.

All values percentages, macro mean across three seeds (same test paragraphs; seeds are not independent texts).

| Segmenter | Char accuracy | Ambiguous block accuracy | Boundary F1 | Word-span F1 | Oracle boundary F1 | Oracle word-span F1 |
|---|---:|---:|---:|---:|---:|---:|
| unigram | 99.952 | 94.604 | 63.911 | 40.075 | 63.941 | 40.141 |
| boundary | 99.952 | 94.604 | 66.950 | 41.647 | 67.027 | 41.759 |
| bigram | 99.952 | 94.604 | 65.488 | 39.624 | 65.580 | 39.754 |

Evidence:
- Unigram: https://github.com/kyrian20/voynich-autoexploration/actions/runs/49967672376
- Boundary backoff: https://github.com/kyrian20/voynich-autoexploration/actions/runs/50001662592
- Word bigram: https://github.com/kyrian20/voynich-autoexploration/actions/runs/50023813560
- Generator-only anchor repair: 0da123baff19138d6fac139483bfd9a9748296f6. Earlier bigram run failed before evaluation (Python substring not found). Corrected run passed, including repeated output byte comparison.

Decision: keep boundary-backoff as current exploratory comparator; the fixed word-bigram variant reduces boundary F1 by 1.462 points and word-span F1 by 2.023 points. Oracle also degrades, so the segmentation method, not character recovery, accounts for this deterioration. No exact spaced paragraph recovered by any variant. Do not select or tune another method on these same Caesar test paragraphs and call the result held-out.

Next: use an independent Latin prose development corpus and a disjoint test author, train a within-word character n-gram plus boundary classifier, freeze smoothing and candidate length using development only, and compare paired word-span F1 to boundary-backoff. Report separately for known and unseen word types and oracle vs decoded strings. Require a reproducible gain before attempting blind Voynich transfer; exact text recovery on a synthetic cipher with a known inverse table does not establish that the manuscript uses it.
