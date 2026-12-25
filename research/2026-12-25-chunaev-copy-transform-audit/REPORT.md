# External method audit: Chunaev copy-transform mining (2026-12-25)

**Status:** literature audit only; not an EXP, not a replication, and not a decipherment.

## Source checked
Petr Chunaev, “Unsupervised Copy-Transform Rule Mining for the Voynich Manuscript: Quantitative Comparison with Natural-Language Baselines,” arXiv:2612.21159, submitted 13 December 2026. Abstract checked at https://arxiv.org/abs/2612.21159. A CatalyzeX listing advertises a code notebook, but this audit did not obtain or verify a canonical source-code repository or a software licence. Do not treat the method as independently reproduced.

## Claims in the preprint abstract
The author reports a copy/edited-copy scoring method against a character-Markov background; comparisons over 20 corpora; word-internal edits and edited-copy weight contrasts against natural-language controls; and, importantly for this project, that the Naibbe cipher of Latin shared both reported copy-transform patterns. The abstract also reports substantial overlap with surrogate models and effects linked to scribal hand and illustration topic.

These are author-reported preprint results, not established facts. The detailed paper, data, exact corpus versions, split manifests, implementation, and licence must be checked before reproducing or incorporating any numerical claim.

## Consequence for our hypotheses
1. The reported similarity between Voynich and Naibbe on copy-transform signatures means those signatures cannot, by themselves, distinguish Naibbe-encoded Latin from a non-lexical copying process.
2. Any proposed discriminator must compare a frozen Naibbe implementation against matched natural-language and non-message generators, using held-out works and page/folio-level splits. Do not train and test on passages from the same work.
3. Preserve separate metrics for exact copying, edited-copy weight, within-word edit position, line-edge effects, and held-out likelihood. Do not collapse them into one aggregate score.
4. Include model-capacity controls and the paper's surrogate/null families if their specifications and code become available.
5. The Naibbe version pinned for our project remains 5145f526b52741a6dca14201147f687e62c7162e; this literature audit does not alter it or any frozen EXP.

## Reproducibility gaps
- Canonical implementation URL and licence not verified.
- Full corpus manifest, exact text editions, preprocessing, and train/test split not yet independently checked.
- No local execution or independent replication performed.
- No result in this report counts toward the experiment register.

## Next action
Obtain the full arXiv source and supplementary materials, identify a canonical code/data release and licence, then reproduce one small synthetic-control case before testing any Voynich pages. In parallel, prioritize the already specified held-out new-author Naibbe pilot with explicit space insertion/deletion and separate glyph-boundary and word-boundary metrics. Do not tune on Cicero.
