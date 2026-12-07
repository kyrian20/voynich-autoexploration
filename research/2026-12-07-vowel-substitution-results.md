# Restricted vowel-substitution recovery — results (2026-12-07)

Category: direct recovery control; no EXP ID. Protocol frozen before evaluation in commit `8ff4ec2a1f038a98e221de419845d4fa7ff68262`. Runner: [script](../../scripts/2026-12-07-vowel-substitution-recovery.cjs), Git blob `04b744e905179dbc3e4156ba7bba5edf4e971c65`. Full calibration vectors and per-pair output are in [JSON results](2026-12-07-vowel-substitution-results.json). The committed runner was executed with Node.js against the pinned source contents; the GitHub source blob IDs are recorded below.

## Primary results

The fixed plaintext-to-ciphertext vowel cycle was `a→e→i→o→u→a`. The search enumerated all 120 possible vowel decodings. It selected a unique maximum with the language-matched dictionary in both corpora:

| Corpus | Calibration pairs | Winning unique-split score | Next-highest score | Selected inverse | Correct 5-letter key? |
|---|---:|---:|---:|---|---|
| Latin, source blob `5c97ce10bcc81960dccd440b7a6fefd97b3d4626` | 758 | 370 | 104 | `uaeio` | Yes, 5/5 |
| Italian, source blob `97bcdbe34b864bbb2ef4dc31abc39a6005a162c9` | 427 | 198 | 98 | `uaeio` | Yes, 5/5 |

On the held-out pairs, the selected key decrypted every joined pair exactly: 2,982/2,982 Latin and 1,688/1,688 Italian. Boundary recovery remained limited by dictionary coverage:

| Corpus | Unique exact boundary | True cut ambiguous | Wrong unique | Wrong multiple | No candidate |
|---|---:|---:|---:|---:|---:|
| Latin | 1,282 | 14 | 2 | 0 | 1,684 |
| Italian | 769 | 57 | 5 | 0 | 857 |

## Cross-language dictionary control

Using the other language's dictionary produced different outcomes. Latin ciphertext with the Italian dictionary selected a wrong inverse (`uaieo`, 3/5 letters correct; calibration score 13 vs 11), with 115/2,982 exact held-out pair strings. Italian ciphertext with the Latin dictionary selected the true inverse (`uaeio`, 5/5; score 25 vs 19), recovering all 1,688 strings exactly. Thus the cross-language comparator can sometimes select the correct key even when its vocabulary is mismatched; it is not a guaranteed negative control. For the latter case, only 54 held-out boundaries were uniquely correct, while 1,629 had no candidate split.

## Limits

This result recovers a deliberately restricted five-vowel key, not an arbitrary 26-letter monoalphabetic substitution. The cipher family and language are known from the control construction. The experiment demonstrates that this dictionary-segmentation score can identify the planted key in these two matched controls; it says nothing about Voynich plaintext. Calibration and evaluation lines are disjoint, but adjacent pairs overlap within lines. Corpus identity is inherited from the pinned Git blobs; source text is not redistributed.

Next: consider an independently seeded five-symbol key and a corpus split by larger physical units, or move to a full-alphabet solver only after specifying and freezing its objective and search budget.