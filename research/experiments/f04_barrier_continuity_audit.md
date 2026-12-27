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
  "permutations": 5000,
  "seed": 20261227,
  "source": "data/transcriptions/eva_zl3b.txt",
  "vertical_consecutive_loci": {
    "empirical_two_sided_p": 0.0683863227354529,
    "null_mean": 0.020209907964157562,
    "null_n": 5000,
    "observed": 0.04347278084040192
  },
  "vertical_pairs": 3605,
  "within_line": {
    "empirical_two_sided_p": 0.6586682663467307,
    "null_mean": -0.31595609360125365,
    "null_n": 5000,
    "observed": -0.30233958649294984
  },
  "within_pairs": 19
}
```
