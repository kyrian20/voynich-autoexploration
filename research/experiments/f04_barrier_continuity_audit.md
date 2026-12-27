# F04 barrier and continuity audit

Exploratory audit only; no EXP ID and no decipherment claim.

```json
{
  "folios": 203,
  "limitations": [
    "exploratory, not a registered EXP",
    "simple Pearson length covariance only",
    "permutations are line/folio constrained but not a full matched positional null",
    "P0 loci only; transcript annotations and tokenization remain consequential",
    "no inference about language, meaning, or decipherment"
  ],
  "parser": "IVTFF lossless lexer; full stop is word separator; uncertain comma, drawing spaces, comments, alternatives and non-glyph annotations are hard barriers",
  "permutations": 5000,
  "seed": 20261227,
  "source": "data/transcriptions/eva_zl3b.txt",
  "vertical_consecutive_loci": {
    "empirical_two_sided_p": 0.0623875224955009,
    "null_mean": 0.01992365070555525,
    "null_n": 5000,
    "observed": 0.04347278084040192
  },
  "vertical_pairs": 3605,
  "within_line": {
    "empirical_two_sided_p": 0.0001999600079984003,
    "null_mean": 0.06841617677211718,
    "null_n": 5000,
    "observed": 0.13038609239729224
  },
  "within_pairs": 26494
}
```
