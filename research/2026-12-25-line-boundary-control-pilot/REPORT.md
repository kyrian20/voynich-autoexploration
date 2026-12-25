# Exploratory line-boundary control pilot (2026-12-25)

**Status:** exploratory audit; not assigned an EXP number; not a decipherment claim.  
**Purpose:** test whether EVA last-character/next-initial-character dependence across paragraph-internal line boundaries is unusual relative to Latin and Italian controls, using VMS-like line lengths where possible.

## Frozen inputs

All inputs are existing repository files on the default branch. Blob SHAs:
- Voynich EVA ZL3b: `data/transcriptions/eva_zl3b.txt` — `2a4533ab9bdfa85db9bad602d590978953055df1`.
- Caesar, *De bello Gallico* Latin: `data/reference_corpora/latin/caesar_de_bello_gallico_latin.txt` — `5c97ce10bcc81960dccd440b7a6fefd97b3d4626`.
- Virgil, *Aeneid* Latin: `data/reference_corpora/latin/virgil_aeneid_latin.txt` — `445fae2435f798df5bf441e9417f5d54f7fa6f96`.
- Cicero, *De officiis* Latin: `data/reference_corpora/latin/cicero_de_officiis_latin.txt` — `6bf8f9838d352d3f1d104bb0a402581ee9d48f58`.
- Dante, *Divina Commedia* Italian: `data/reference_corpora/italian/dante_divina_commedia.txt` — `97bcdbe34b864bbb2ef4dc31abc39a6005a162c9`.

## Method

For VMS, use paragraph-internal P0 continuation rows, stripping IVTFF annotations, bracketed uncertainty/alternatives and non-lowercase EVA characters. The measured pair is the final character of the preceding token and initial character of the next token. Paragraphs are reconstructed from IVTFF P0 markers: @P0, *P0 or =P0 starts a group; +P0 continues the immediately preceding sequential line in the same folio. The permutation uses 4,999 permutations, seed 20261225, and shuffles right endpoints only within reconstructed paragraph groups.

For prose controls, strip the Project Gutenberg front/back matter, tokenize alphabetic words, retain paragraphs of at least 40 words, and split each paragraph into pseudo-lines by cycling through the observed VMS P0 line token-count template (247 paragraph groups, 3,604 lines; mean 8.843 tokens/line). Measure within-pseudo-line and across-pseudo-line endpoint MI. Permutation null: shuffle right endpoints within each original control paragraph, 1,999 permutations, fixed seeds 20261225–20261227 by corpus. These pseudo-lines are a length-matched approximation, not historical line breaks.

Dante is treated separately: retain actual poetic verse lines with 3–12 words, group successive lines into tercets, and measure boundaries between adjacent lines within each tercet; 1,999 permutations, seed 20261229. This is not directly comparable to prose pseudo-lines.

Mutual information is plug-in empirical MI in bits. Empirical p is (1 + number of permuted statistics >= observed)/(B + 1).

## Results

### Voynich paragraph-internal P0 boundaries

- 3,604 adjacent P0 line boundaries in 250 reconstructed paragraph groups across 202 folios.
- Observed MI: **0.048839 bits**.
- Null mean: **0.039964 bits**; null SD: **0.003472 bits**.
- 41/4,999 null values >= observed; empirical **p = 0.0084**.

### Latin prose controls (VMS-like pseudo-lines)

| Corpus | Paragraphs | Words | Pseudo-boundaries | Within-line MI | Boundary MI | Null mean | Null SD | Empirical p |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Caesar, *De bello Gallico* | 176 | 19,254 | 2,246 | 0.047645 | 0.110442 | 0.091952 | 0.006772 | 0.0055 |
| Virgil, *Aeneid* | 346 | 63,207 | 6,931 | 0.076158 | 0.101413 | 0.029216 | 0.002327 | 0.0005 |
| Cicero, *De officiis* | 835 | 92,621 | 9,966 | 0.076087 | 0.111531 | 0.069728 | 0.003042 | 0.0005 |

### Italian poetic control (actual verse)

- Dante: 14,240 verse lines, 4,746 tercets, 9,492 inter-line boundaries.
- Within-verse-line MI: **0.170493 bits**.
- Between-verse-line MI: **0.022135 bits**.
- Null mean: **0.015653 bits**; null SD: **0.001050 bits**; empirical **p = 0.0005**.
- This poetry/tercet result is descriptive and not directly comparable to the prose pseudo-line results.

## Interpretation and limitations

1. The VMS boundary MI is lower than the three Latin prose pseudo-line estimates and higher than the Dante verse-line estimate. Genre and line construction differ; this is not a controlled direct comparison.
2. All controls show statistically detectable boundary dependence under their own permutation null. A low or nonsignificant VMS result cannot be inferred merely by comparing the p-values across corpora.
3. The controls' pseudo-lines were generated from a repeating VMS line-length template, not original manuscript line layout. Text paragraphs in Gutenberg editions may include editorial structure, and Caesar's extracted word count is notably smaller than the other corpora.
4. The VMS statistic is an EVA endpoint-character proxy, not STA1 whole-stroke segmentation, and does not model actual word boxes, glyph segmentation uncertainty or physical layout. Paragraph grouping depends on interpreting IVTFF P0 markers; malformed or nonsequential rows are not joined across gaps.
5. The null shuffles right endpoints within strata; it is a conditional association test, not a generative language model. Plug-in MI is sample-size and alphabet-support sensitive.
6. No Naibbe, Kummervold or plaintext cipher arm is tested here. No plaintext is recovered. This pilot must not be used to claim a line-resetting grammar or to reject every message-preserving cipher.

## Next falsifiable step

Do not tune the method on these corpora. Implement a versioned script with explicit paragraph segmentation, a non-cycling seeded line-template assignment, matched numbers of boundaries and alphabet-support diagnostics; add a separate negative control that randomizes word order within paragraphs. Then run the same frozen procedure on a held-out author/text not used in method selection. Keep the STA1 reproduction as a separate gate requiring the exact source archive and whole-stroke transcription.
