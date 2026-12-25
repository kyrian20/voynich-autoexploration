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


## Full-text check (2026-12-26)
The full arXiv text was inspected, not just the abstract. This sharpens the interpretation:

- The Naibbe comparator is reported with held-out edited-copy responsibility 0.309 (BO=2) and 0.300 (BO=3); medial edits are the largest fitted edit-weight share. This confirms that these copy/edit signatures are not a discriminator against Naibbe (paper §5.6.1; arXiv lines 996–999 and 460–465).
- The paper itself warns that these counts neither directly test corpus differences nor distinguish all ciphers from copying mechanisms. Under segment restrictions, most block-shuffle surrogates reach the Voynich gain; only EVA retains an above-natural-language edited responsibility in the segment-partitioned comparison, while v101 falls within the natural-language range (paper lines 56, 461–465).
- The main unrestricted EVA/v101 comparisons allow candidate windows to cross folio and paragraph boundaries. The non-Voynich baselines use source-wide segments, not chapter boundaries. The author explicitly identifies this as a limitation (lines 401–409).
- Configuration selection is source-specific (window W and smoothing choices); the author acknowledges that this confounds pure cross-source comparisons and calls for a shared-configuration comparison (lines 413–418 and 1028–1030).
- The objective is an explanation score conditioned on observed targets, not a normalized token likelihood; fitted responsibilities are not calibrated copying-event rates (lines 40–43 and 1024–1027).
- The method only captures one contiguous insertion, deletion or substitution plus exact copying; multi-site edits are outside the model (lines 1031–1033).

### Updated replication decision
Do not implement the complete Chunaev model as a competing likelihood until its exact code, data manifest and licence are verified. A useful small independent check is instead a **frozen shared-configuration diagnostic**: use the pinned Naibbe revision already required by this project, train on one Latin author/work and test on a different Latin work, with no chapter/folio boundary crossings; compare uniform, cryptographic/card-weighted and linguistic/trigram weighting under identical candidate windows and smoothing. Report exact-copy mass, edited-copy mass, edit-position shares and boundary sensitivity separately. This does not reproduce Chunaev's method; it tests whether the specific Naibbe mechanism can reproduce the signature under our own matched split.

No experiment is counted by this literature audit. No EXP or frozen source was modified.
