# Restricted monoalphabetic substitution recovery — frozen protocol (2026-12-07)

Category: direct recovery control; exploratory; no EXP ID. This is a bridge beyond the previously completed unknown Caesar-shift control. It does not evaluate Voynich text.

## Question
Can unique two-word dictionary segmentation select an unknown monoalphabetic substitution over a declared five-symbol subset, and does the selected key recover held-out pairs?

## Pinned controls and split
Use the identity-verified corpus blobs and anchors:
- Latin: `data/reference_corpora/latin/caesar_de_bello_gallico_latin.txt`, anchor `GALLIA est omnis`, blob `5c97ce10bcc81960dccd440b7a6fefd97b3d4626`.
- Italian: `data/reference_corpora/italian/dante_divina_commedia.txt`, anchor `Nel mezzo del cammin`, blob `97bcdbe34b864bbb2ef4dc31abc39a6005a162c9`.

For each source, take 1,000 physical lines starting at the anchor line. Normalize NFD, remove combining marks, lowercase, and extract ASCII alphabetic tokens. Build the dictionary from all tokens in lines 1–500; use only adjacent within-line pairs from lines 501–600 for key calibration and lines 601–1000 for held-out evaluation.

## Frozen cipher and search
Apply this fixed forward substitution to each token's letters before concatenating each adjacent pair: plaintext `a→e, e→i, i→o, o→u, u→a`; leave consonants unchanged. This is a bijection only on the vowel subset, not a full-alphabet substitution.

Enumerate every one of the 5! = 120 bijections from ciphertext vowels `aeiou` to plaintext vowels. For each candidate, decrypt each calibration concatenation and score the number of pairs with exactly one internal split whose two parts both occur in the training dictionary. Choose the unique maximum only; abstain on a tie. Never inspect held-out results when choosing or editing the rule.

Repeat candidate selection for each corpus using (a) its own training dictionary and (b) the other corpus's training dictionary as a cross-language negative comparator. Report the full 120-score calibration vector or a lossless equivalent (top ties plus checksum of vector), selected key, whether it equals the fixed true inverse mapping, held-out key-letter accuracy, and the five outcome counts: exact unique boundary, true cut ambiguous, wrong unique, wrong multiple, zero candidates. Count exact decrypted pair strings separately. Also report calibration tie/abstention.

## Interpretation and constraints
This tests a deliberately restricted cipher family with a visible five-letter support and known plaintext controls. It does not establish an unknown language, recover arbitrary monoalphabetic keys, or provide evidence about the Voynich. Calibration/evaluation lines are disjoint, but adjacent pairs overlap within lines. Corpus identities are inherited from the pinned Git blobs; do not redistribute source text. Preserve all negative outcomes and do not tune the score after seeing them.