# Monoalphabetic frequency baseline — results
Category: direct recovery; no EXP. Frozen protocol commit eb4b6372c1fe391c49377515a72dfbeae8398b0a; protocol blob 56a83bf774e2bbb169f1b9a922a0511396a27edb. Executed exact JS function from protocol against matching source blobs.
```json
[
  {
    "sha": "5c97ce10bcc81960dccd440b7a6fefd97b3d4626",
    "keyCorrect": 12,
    "chars": 19661,
    "correct": 11159,
    "wordN": 3323,
    "words": 264,
    "pairs": 2982,
    "exact": 10,
    "wrongUnique": 12,
    "ambiguous": 0,
    "zero": 2960
  },
  {
    "sha": "97bcdbe34b864bbb2ef4dc31abc39a6005a162c9",
    "keyCorrect": 13,
    "chars": 8099,
    "correct": 3145,
    "wordN": 1981,
    "words": 269,
    "pairs": 1688,
    "exact": 9,
    "wrongUnique": 107,
    "ambiguous": 9,
    "zero": 1563
  }
]
```
Frequency-only baseline, arbitrary fixed permutation, known alphabet and cipher family. Source identity inherited; no independent source verification. No Voynich data or reserved folios evaluated. Pair lengths supplied. Next: frozen bigram optimization with independent restarts, compare against this baseline. No EXP changes.
