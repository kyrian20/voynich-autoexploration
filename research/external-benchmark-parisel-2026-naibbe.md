# External benchmark update: Parisel 2026 and Naibbe

Date checked: 2026-12-26

## Source and version control
Christophe Parisel, “Evidence of Layered Positional and Directional Constraints in the Voynich Manuscript: Implications for Cipher-Like Structure”, arXiv:2604.19762.
- https://arxiv.org/abs/2604.19762
- First submitted 2026-03-26; public full text currently displays 2026-06-18.
- Preprint, not peer-reviewed confirmation.
- Current manuscript describes RF1b-e EVA, 37,016 VMS words / 5,820 sentences, with English, French, Hebrew and Arabic comparison corpora. Generalizations are explicitly limited to those four comparison languages.

## Important correction to earlier Naibbe score
An earlier version/reporting of this benchmark was described as Naibbe scoring 1/4. **Do not carry that score forward as the current result.** A current public report dated approximately two weeks before this check (Popular Mechanics, 2026-12-12) states that Parisel recalibrated the criterion separately for Currier A and B and removed the Naibbe result; therefore there is no current Naibbe score under the revised rules. This is a secondary report of the revision, not an independently reproduced result:
- https://www.popularmechanics.com/science/a74580502/voynich-manuscript-code/

The currently accessible arXiv text describes the four-signature criterion and reports that its two tested generator classes (slot-based and Cardan grille) fail the joint criterion. Its current methods/results sections do not provide a recalibrated Naibbe score. The safe statement is therefore: **Naibbe has not been shown to pass the revised dialect-specific four-signature criterion; its score is unavailable/not reported under the current calibration.** Do not say it currently scores 1/4 or failed three of four unless citing an explicitly versioned earlier analysis.

The four signatures are: (1) boundary concentration (E→S), (2) bilateral positional extremity, (3) cross-boundary mutual information, and (4) boundary-distribution shape. Parisel calibrates Currier A and B separately. The paper also shows that the RTL/LTR directional dissociation can arise from word-level Markov resampling (10/10 simulations), so that dissociation alone is not diagnostic.

## Consequence for our Naibbe work
1. Do not frame success at recovering synthetic Latin letters as evidence that Naibbe explains the Voynich.
2. Keep the existing Sallust inverse pilot as a decoder-recovery benchmark only.
3. Before comparing Naibbe, implement the revised A/B four-signature definitions exactly or document any divergence; report each component and joint pass/fail.
4. Test whether a stateful deck posterior/forward variant changes the four-signature profile, while keeping the pinned encoder 5145f526b52741a6dca14201147f687e62c7162e unchanged. Any variant must be separate and explicit.
5. The proposed stateful posterior has not yet been implemented or run in Actions.

## Reproducibility / limitations
- The revised Naibbe score has not been independently reproduced in this repository.
- Parisel's corpus, tokenization and positional definitions differ from our ZL3b/IT2a datasets; numeric comparison requires harmonizing definitions and documenting conversions.
- The result is a constraint on tested generator classes, not proof that every stateful or modified Naibbe-like cipher fails, and not a decipherment.
- No new EXP identifier: this is literature integration, not a completed experiment.

## Citation
Parisel, C. (2026). arXiv:2604.19762. https://doi.org/10.48550/arXiv.2604.19762
