# EXP-590 folio-cluster sensitivity: independent artifact review

Date: 2026-12-26
Type: audit/review of an existing Actions output; NOT a new EXP and NOT a decipherment claim.

## Provenance
- Repository: kyrian20/voynich-autoexploration
- Source run: https://github.com/kyrian20/voynich-autoexploration/actions/runs/51934545897
- Run head commit: d43f60f4a3508357d4115704f301d1d9ef742382
- Source transcription: data/transcriptions/eva_zl3b.txt
- Source SHA-256: bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc
- Artifact: daiin-folio-sensitivity-2026-12-26
- Artifact ID: 17907695379
- GitHub artifact digest: sha256:7b6f09f5eb2ca4b6e1e03e630ec8e63d47793964a4e72c3b3454d30eaa5b1e11
- Retrieved ZIP: daiin-folio-sensitivity.zip; contents independently inspected after download.

## Recovered results
- 5,376 parsed lines; 227 folios.
- Currier A: 114 folios, 109 with daiin; 423 daiin-bearing lines; 60 start with daiin; 104 end with daiin.
- Currier B: 83 folios, 77 with daiin; 283 daiin-bearing lines; 91 start with daiin; 27 end with daiin.
- Within-line exchangeability baseline: A observed starts 60 vs expected 70.460 (SD 7.481; z=-1.398); B observed 91 vs expected 33.264 (SD 5.349; z=10.795).
- Folio-cluster bootstrap (20,000 replicates; seed 20261022): unweighted mean folio-rate difference A minus B = -0.179871; percentile 95% interval [-0.271083, -0.090769].

## Interpretation
The exact token daiin has strongly different line-initial placement in Currier B than in A under this simple within-line exchangeability baseline. The cluster-bootstrap interval also separates the descriptive folio means. This supports a dialect-conditioned positional distinction, not a lexical meaning, language identification, or decipherment.

The baseline is intentionally simplistic: it permutes each line's observed token multiset uniformly and does not model syntax, word classes, or line composition. The bootstrap includes only folios with at least one daiin-bearing line and is descriptive. The token was selected in prior exploratory work, so no confirmatory p-value is claimed. ZL3a, ZL3b, and IT2a are alternate transcriptions of one manuscript, not independent witnesses.

## Reproduction
The source workflow invokes:
`python tests/test_exp590_folio_cluster_sensitivity.py`
and
`python scripts/exp590_folio_cluster_sensitivity.py`.
The corresponding artifact is produced by run 51934545897. No archived EXP result was overwritten.

## Decision
Treat this as a sensitivity audit of the existing EXP-590 line-position analysis. Do not increment the experiment count. A genuinely new test would need a pre-registered, position-matched comparison across multiple tokens and independent physical folio groups, with correction for token selection and a control for line length and Currier composition. It does not replace the required Naibbe blind-state inversion pilot.
