# Blind two-token boundary recovery — Latin/Italian controls

Category: direct recovery; exploratory, no EXP. Freeze before calculation. This is an instrument control, not a Voynich plaintext hypothesis.

## Sources and split
Use the identity-verified corpus blobs from BC-2026-10-22:
- Latin: data/reference_corpora/latin/caesar_de_bello_gallico_latin.txt, anchor `GALLIA est omnis`, blob `5c97ce10bcc81960dccd440b7a6fefd97b3d4626`.
- Italian: data/reference_corpora/italian/dante_divina_commedia.txt, anchor `Nel mezzo del cammin`, blob `97bcdbe34b864bbb2ef4dc31abc39a6005a162c9`.

For each source, locate the exact anchor and take the next 1000 physical lines, including the anchor line. Normalize NFD, remove combining marks, lowercase, and extract ASCII alphabetic tokens. Build a set dictionary from all tokens in lines 1–500; evaluate only adjacent token pairs within physical lines 501–1000. For every test pair, concatenate its two tokens, enumerate every internal split, and check the two parts independently against the training dictionary. Do not cross line boundaries, use punctuation as tokens, or tune any parameter.

## Outcomes
Report per corpus:
- dictionary size and eligible pair count;
- exact original cut present: unique vs ambiguous;
- original cut absent: zero candidate splits, one wrong split, or multiple wrong splits;
- unique exact recovery rate over all eligible pairs and among pairs where the original cut is present.
Preserve raw counts. These are normalized token boundaries, not original punctuation or full-text plaintext recovery.

## Known-key pipeline positive control
On the same Latin and Italian held-out pair sets, join the two original tokens, Caesar-encrypt letters by +7, remove the boundary, then decrypt using the fixed known inverse shift −7 before applying the same dictionary split test. The expected output is the original pair; report exact unique, ambiguous, wrong unique, wrong ambiguous, and zero counts. This checks pipeline reversibility only; it is not unknown-key recovery. Do not evaluate any Voynich token in this cycle.

Source identity comes from the earlier BC report and is inherited, not independently reverified. Do not redistribute corpus text. Record execution language/runtime, exact procedure, results and limits.