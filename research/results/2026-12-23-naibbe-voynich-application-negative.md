# Naibbe v2 blind application to Voynich EVA — 2026-12-23

## Status
Completed successfully in GitHub Actions. This is a negative exploratory result, not a decipherment.

- Workflow run: https://github.com/kyrian20/voynich-autoexploration/actions/runs/51371155273
- Run ID: 51371155273; job `apply` completed success.
- Artifact: `naibbe-voynich-application`, artifact ID 17678454145.
- Artifact SHA-256 (GitHub): `79647deefba68e22f33f410f8bed61e6485c9299bea0c494ec5d4d7fed4c1d3e`
- JSON output SHA-256: `489620f2ab50bc99c12da70e79a78ff81b902d0d7de890ca2d736baf7f3233af`
- Script SHA-256: `60e233f04805b0bf17ce466f985b0aead5b41cd87b72674fd3e2613ec0494dca`
- Pinned Naibbe source: `5145f526b52741a6dca14201147f687e62c7162e`
- EVA transcription SHA-256: `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`
- Parser fix commit: `4e78ee9a09f2ce2916d8031fdaf93e21b269d73a`

## Method
Applied the Naibbe v2 inverse to the first 40 eligible EVA P0 lines, in order, from the pinned ZL EVA 3b transcription. The character-language model was trained on up to 500 Caesar *De bello Gallico* lines only. Compared uniform, cryptographic card-weighted, and Caesar trigram ranking. No images, folio meanings, or known plaintext cribs were used.

## Observations
- 40 lines processed.
- 24,140 unique-inverse glyph tokens in the decoder catalog.
- 81.7679558% of EVA tokens in the sample received an output under the crypto path; the remainder were un-decodable under this restricted inverse.
- Outputs are mostly short, non-word-like letter sequences, not coherent Latin sentences. E.g. f1r lines 1–3 under crypto: `? in e ? s ab ? ui ol o io sn`; `miot us a o ia ? g ? ls ls ms`; `gc apit a ia litt ll mdi mt`.
- Uniform, crypto and trigram outputs often coincide; language ranking does not produce a stable coherent linguistic gain.
- This is not a faithful full implementation of all possible Naibbe states: it keeps only uniquely invertible emitted glyph tokens, and the LM resets at EVA word boundaries.

## Conclusion
The current Naibbe inverse, as implemented in this pilot, does not produce a plausible Latin translation of the sampled Voynich text. This is evidence against this restricted model/decoder configuration, not a proof against every Naibbe variant and not evidence for any alternative plaintext.

## Next falsifiable action
Freeze this negative result. Do not tune against these 40 lines. Next compare a separately specified character-level substitution/transposition family and a syllabic encoding baseline on held-out Latin/Italian author controls with explicit insertion/deletion of spaces. Freeze the scoring procedure before applying it to a reserved Voynich folio. Keep letter recovery, glyph-boundary recovery and word recovery as separate metrics.
