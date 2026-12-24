# Oracle segmentation audit — 2026-12-24

Status: static code audit completed; no new corpus run and no Voynich claim.

## Why the previous 0/90 exact-word result is not a decoder result

The Sallust runner's `add()` function applies the same `segment(pred)` routine to every predicted string, including the oracle condition where `pred === truth.join("")`. The routine is trained only on the 1,500 eligible Aeneid training rows and has no access to the Sallust reference boundaries. Consequently, the oracle's 0/90 exact word-sequence score means only that this Aeneid-trained segmenter did not reproduce the Sallust source tokenization exactly. It does **not** mean the oracle decoder failed to recover the words or that Naibbe decoding lost them.

The existing oracle word-boundary/span F1 (reported alongside the other decoders) is also a measurement of this separate segmenter's output, not of the decoder. This should be labelled explicitly in any summary.

## Static code findings

1. `segment(s)` performs a Viterbi search over all substrings up to 20 characters. A known training word receives `log(.99 * frequency / N)`; an unknown substring receives a heuristic character-length score `log(.01 * .2) + (length-1)*log(.8) + character unigram log-likelihood`.
2. These known/unknown scores are not a normalized, calibrated word-boundary model. The .99/.01 mixture and .2/.8 length terms are hand-set; the character likelihood is added only for unknown words. Thus known and unknown candidates are not scored under a single coherent generative model.
3. The lexicon is Aeneid-only, while the held-out text is Sallust. Proper names, inflections and author-specific vocabulary can be OOV. Exact token-sequence accuracy is especially brittle under this domain shift.
4. The oracle branch supplies the exact concatenated plaintext but still passes it through the Aeneid segmenter. Therefore it is a segmentation ceiling diagnostic, not an oracle for word recovery.
5. The runner's word-boundary and word-span F1 are computed from the same predicted segmentation. They must be reported as segmentation metrics, separate from letter decoding metrics.

## Corrected reporting contract

For every held-out passage and every decoder, report separate layers:

- **Character layer:** letter edit distance/rate and exact concatenated plaintext.
- **Oracle segmentation ceiling:** run the unchanged segmenter on exact reference letters; report boundary F1, span F1 and exact-token-sequence rate. Label this as cross-author segmentation ceiling.
- **Decoder-plus-segmenter:** run the same segmenter on decoded letters; report the same segmentation metrics, clearly labelled as a pipeline score.
- **Reference-boundary diagnostic:** evaluate the decoder's character string against the reference character string while using the known reference word offsets only as an analysis mask. Do not feed those offsets into decoding. This isolates character errors near true boundaries without pretending the decoder inferred spaces.
- **Unknown-word analysis:** report held-out token OOV rate against the Aeneid lexicon, separately from segmentation accuracy.

Do not change the frozen runner or retroactively replace its results. Preserve the existing output and hashes.

## Next preregistered experiment

Create a new, separately versioned diagnostic using the same frozen Aeneid-to-Sallust split and seeds:

1. First compute oracle segmentation ceiling on exact Sallust concatenated text.
2. Add a held-out lexicon/OOV audit and per-passage boundary confusion counts.
3. Compare the legacy segmenter with a normalized semi-Markov segmentation model whose word and unknown-word probabilities are calibrated on training/development only. Freeze all parameters before test scoring.
4. Include an oracle-boundary score (reference boundaries supplied only to the scorer) and a blind-segmentation score as distinct endpoints.
5. Add a second held-out author only after the design and thresholds are frozen; do not tune against Sallust.
6. Keep all Voynich folios out of model selection. Only after natural-language controls demonstrate valid segmentation should the segmentation method be applied descriptively to Voynich EVA transcriptions.

## Decision

The previous experiment supports a narrow character-recovery result for a simplified fixed-digraph channel. Its 0/90 exact word-sequence result is dominated or potentially dominated by a separate cross-author segmentation stage and cannot be interpreted as a failure of the character decoder. The correct next step is to quantify the oracle segmentation ceiling and OOV rate before drawing further conclusions.
