# External model audit: Zandbergen word-block model M2 (2026-12-26)

**Status:** literature/method audit only; not an EXP, not a replication, and not a decipherment.

## Sources checked
- René Zandbergen, “A new model for Voynich MS words (word blocks)”, M2 page, latest update 9 December 2026: https://voynich.nu/wmod/index.html
- “Model quality evaluation”, M2, latest update 7 December 2026: https://voynich.nu/wmod/m5_quality.html
- “Exploring a verbose cipher”: https://voynich.nu/wmod/s-h_verbose-cipher.html
- University of Malta, official 9 December 2026 programme: https://www.um.edu.mt/events/voynich2026/programme/

## Reported word-block model
The author describes Voynich word tokens as one or more blocks. Approximately 71% of tokens are said to consist of one block, including all of the most frequent word types. A block can contain an optional prefix, root elements (core plus optional runs of EVA e), and a final.

For M2 the author reports:
- 50,183 block tokens and 4,003 block types in the evaluated text.
- 47,362 tokens (94.4%) classed valid and 2,138 (4.3%) acceptable; combined token recall 98.6%.
- 3,307 types (82.6%) valid and 380 (9.5%) acceptable; combined type recall 92.1%.
- The broad model generates about 385 million possible types, giving the author's estimated precision of 9.6e-6; even after proposed restrictions, the page says precision is not a reliable quality measure.

These are author-reported fit/coverage values, not an independent held-out test. The model is explicitly text-specific and the author says natural languages do not have a directly comparable word grammar. The page also notes missing comparisons and unresolved mapping from block-type recall to whole-word recall.

## Verbose-cipher discussion: important negative constraint
The author explicitly says the text is **not assumed** to be a verbose cipher. The exploratory simplification requires a long series of substitutions and reductions. It creates 14–18 root elements and five finals, selected partly with the intention of approaching a consonant/vowel inventory. The resulting frequency distribution has a very frequent symbol (~21%); the author notes this is unusually high and is partly increased by one chosen substitution. The page states that the mapping to letters is arbitrary and that even if the manuscript were a verbose cipher, a meaningful mapping is considered entirely unlikely given the many arbitrary choices.

Therefore this is a useful, explicit structural hypothesis generator, not evidence for a Latin/Italian plaintext or a successful inverse cipher. Do not copy its substitutions into the Naibbe pipeline or optimize them against candidate words.

## Consequences for this project
1. Add M2 as an external word-structure model to compare with the frozen EVA/IVTFF token views, but keep the author's categories and our transcription tokenization distinct.
2. Any evaluation must use a preregistered split by physical leaf/folio and test whether the rules generalize to held-out leaves, not merely cover the same corpus used to design them.
3. Report token recall, type recall, generative vocabulary size and precision separately. High coverage alone is not discriminative.
4. For verbose-cipher hypotheses, require a fixed, independently motivated glyph-to-letter mapping and successful recovery of held-out Latin/Italian phrases. Do not select substitutions because they create plausible vowel/consonant counts.
5. The official Malta programme included talks on word structure, orthography, word relations, seriation and vertical patterns; proceedings are not yet available from the official programme. Track the eventual reviewed papers before treating conference talks as settled results.

## Relevance to Naibbe
M2 does not test the pinned Naibbe cipher and supplies no reason to change its version or the existing Naibbe-vs-language plan. The next discriminating task remains the frozen new-author Naibbe control with shared candidate windows and separate letter, glyph-boundary and word-boundary metrics. Do not tune on Cicero.

## Reproducibility and status
- This is a source-based audit; no external code/data licence was identified for M2 in the pages checked.
- No new experiment is counted.
- No EXP or frozen source was modified.
- Naibbe remains pinned at `5145f526b52741a6dca14201147f687e62c7162e`; contextual reference remains `aaf31b50f549b7f987a9c20e24f420c4656b7432`.
