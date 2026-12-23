# Naibbe–Sallust independent space-noise control: artifact review

Date: 2026-12-23

## Provenance
- Workflow run: https://github.com/kyrian20/voynich-autoexploration/actions/runs/51163422193
- Artifact: `naibbe-sallust-independent-space-noise`, ID `17591633301`
- Workflow job: `reproduce`, completed/success.
- Executed source commit: `2bde0183cc2aa98607ec93e1173f35c89a697ccf`
- Current repository HEAD at review: `b6a3cc343b9be3c377f1e4df529c7ff717a252bf`
- Script: `research/2026-12-22-naibbe-sallust-independent-space-noise/run.js`
- Script SHA-256: `d1eff28f81d0528828c5963428bf13120273c9052ebd5ccf51ac002dd4261647`
- Result JSON SHA-256: `afcf6dee69bcfc9ed36efaa9c3ae6c718be06a1836085ae48b941f8ce35c0671`
- Naibbe model source pin: `5145f526b52741a6dca14201147f687e62c7162e`
- Context reference: `aaf31b50f549b7f987a9c20e24f420c4656b7432`
- Corpus source commit: `ec4cd4eacc2fb15239e769bb45e8cc4770ee2412`
- Tables SHA-256: `4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec`
- Aeneid SHA-256: `09487e651b9d8407ca7677152d006b974c88080129c8f70c3ad1227ae316499e`
- Sallust SHA-256: `a822a627901ca9b9d31d6dee3e229f2f939b6a2bb1795c837624ccd16831de80`
- The archived `result.json` and `rerun.json` are byte-identical.

## Design
Simplified Naibbe-derived fixed-digraph transfer control, not a full historical Naibbe implementation. Train on 1,500 eligible Aeneid lines (55,634 letters; 9,419 words); test on 30 eligible Sallust Catilina sections (3,695 letters; 646 words). Three seeds yield 90 runs but reuse the same 30 sections. Compare uniform inverse choice, cryptographic probability weighting, and a Caesar/Aeneid character bigram language ranking. Space deletion and insertion are independently varied at 0%, 10%, and 25%, plus 25% combined. Decoder is given the true noise rates. The encoder emits fixed two-letter blocks.

## Main results
At zero space noise:
- Uniform: letter error 0.884%; 54/90 exact letter strings; word error 62.13%; word-span F1 0.470.
- Probability-weighted: letter error 0.631%; 60/90 exact strings; word error 61.66%; word-span F1 0.473.
- Language-ranked: letter error 0.144%; 82/90 exact strings; word error 61.15%; word-span F1 0.479.
- Oracle letters: 90/90 exact; word error still 60.53%, because the Aeneid-trained segmenter does not transfer well to Sallust.

At 25% deletion + 25% insertion:
- Probability-weighted: letter error 5.53%; 10/90 exact strings; glyph-boundary F1 0.955; word-boundary F1 0.490.
- Language-ranked: letter error 1.21%; 46/90 exact strings; glyph-boundary F1 0.988; word-boundary F1 0.666; word-span F1 0.446.

At 25% insertion alone, language-ranked letter error is 0.47% and word-boundary F1 0.677; at 25% deletion alone, 0.49% and 0.694 respectively. This asymmetric behaviour is specific to the toy channel and decoder assumptions.

## Interpretation and limitations
The experiment is a useful independent-author sanity check for insertion/deletion of inter-glyph spaces. It shows that the language model can recover many letters under this simplified encoder, while word segmentation remains poor even with oracle letters. It does NOT validate the model as a Voynich decoder:
1. It is not the full Naibbe state machine; it emits independently selected fixed digraph blocks.
2. The decoder is told the true deletion/insertion rates and fixed block rule.
3. Three seeds are repeated stochastic draws on the same 30 Sallust sections, not 90 independent texts.
4. The Aeneid-trained word segmenter transfers poorly to Sallust, as shown by the oracle's 60.53% word error.
5. No Voynich folio was evaluated; no plaintext or translation is inferred.

## Next falsifiable action
Keep this result frozen. Before any Voynich application, test the segmentation model on a second independent Latin author and an independent Italian author, measuring letters, glyph boundaries, word boundaries and exact word spans separately. Then test a full Naibbe inverse on a frozen held-out natural-text control with independently inserted/deleted spaces. Do not tune on Voynich output or on the Sallust sections above.
