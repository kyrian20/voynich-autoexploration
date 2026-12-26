# External benchmark update: Parisel 2026 and Naibbe

Date checked: 2026-12-26

## Source
Christophe Parisel, “Evidence of Layered Positional and Directional Constraints in the Voynich Manuscript: Implications for Cipher-Like Structure”, arXiv:2604.19762 (first submitted 2026-03-26; current public record checked 2026-12-26).
- https://arxiv.org/abs/2604.19762
- Public full-text mirror consulted: https://www.alphaxiv.org/abs/2604.19762
- This is a preprint, not treated here as peer-reviewed confirmation.
- The preprint uses RF1b-e EVA, 37,016 VMS words / 5,820 sentences and compares English, French, Hebrew and Arabic. The author explicitly limits natural-language generalizations to those four comparison languages.

## Relevant reported result
The paper defines a four-signature joint criterion: (1) boundary concentration, (2) bilateral positional extremity, (3) cross-boundary mutual information, and (4) Zipfian boundary distributions. In its reported benchmark, the Naibbe cipher scores **1/4**, failing E→S, cross-boundary MI and Zipfian shape. The paper attributes this to structural properties of the tested card-independent encryption mechanism. This is a reported external result, not a result independently reproduced in this repository.

The paper also cautions that the RTL/LTR directional dissociation can be reproduced by word-level Markov resampling (10/10 simulations), so that dissociation alone is not a diagnostic. Its strongest claimed distinctions are the four joint positional signatures; comparison set is limited to four languages and one EVA transcription.

## Consequence for our Naibbe work
1. Do not frame success at recovering synthetic Latin letters as evidence that Naibbe explains the Voynich.
2. Keep the existing Sallust inverse pilot as a decoder-recovery benchmark only.
3. Add Parisel's four-signature vector as a prespecified *forward-model* external benchmark for any Naibbe variant. Report each component and joint pass/fail; do not tune against VMS held-out folios.
4. Test whether stateful deck depletion changes those signatures before claiming the card-independent mechanism is the cause. The pinned encoder at 5145f526b52741a6dca14201147f687e62c7162e must remain unchanged; variants must be separate, explicit implementations.
5. The proposed stateful posterior is not yet implemented or run in Actions in this update.

## Reproducibility / limitations
- The external 1/4 score has not yet been replicated from the paper's exact code/data and parameter sweep.
- The paper's VMS corpus, tokenization and positional definitions may differ from our ZL3b/IT2a datasets. A direct numeric comparison requires harmonizing those definitions and documenting the conversion.
- The result is a constraint on the tested Naibbe implementation, not a proof that every stateful or modified Naibbe-like cipher fails, and not a decipherment.
- No new EXP identifier assigned: this is a literature-integration note, not a completed experiment.

## Citation
Parisel, C. (2026). arXiv:2604.19762. https://doi.org/10.48550/arXiv.2604.19762
