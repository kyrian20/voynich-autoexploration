# F04 matched-language controls — 2026-12-06

**Status: exploratory, descriptive result; not a decipherment. Category: statistical discrimination.** Protocol: [`research/2026-12-06-f04-language-control-protocol.md`](../2026-12-06-f04-language-control-protocol.md), amended before computing control metrics after the Latin source-capacity check: [`protocol-amendment-1.md`](../2026-12-06-f04-language-control-protocol-amendment-1.md).

## Question and method

Does the within-line versus eligible line-boundary word-length covariance contrast observed in ZL3b fall within what known Latin prose and Italian verse produce under the same line layout?

The full P0 layout needed 32,844 valid word slots; the verified Caesar control contains 20,524 tokens. The first run stopped at the capacity check and computed no statistic. The frozen amendment selected 2,366 complete P0 rows across the manuscript by ascending SHA-256 of `page_id.locus`, retaining 19,999 valid slots and one unused target slot. Selection used only line identifiers and valid-slot counts. The same row mask and line order were used for Voynich and both controls; selected IDs are archived in `selected-line-ids.txt` and their SHA-256 is recorded below.

For the controls, the tokenizer reads only the named literary body between Gutenberg delimiters, normalizes to NFC, lowercases, and counts Unicode-letter tokens; original punctuation and source line breaks are discarded. Text words are assigned in order to the valid slots. The statistic is Pearson r for neighboring token lengths within a line and for eligible between-line pairs, with Δr = within r − between r. Each control also gets 1,999 within-line permutations preserving each generated line’s exact length multiset, slot count, and invalid-slot mask.

## Results

| Text | Within-line r | Between-line r | Δr | Null mean Δr | Null 95th percentile | Null exceedances of observed |
|---|---:|---:|---:|---:|---:|---:|
| Voynich ZL3b subset | 0.16820 | 0.01897 | 0.14923 | — | — | — |
| Caesar, Latin prose | 0.00277 | −0.04323 | 0.04601 | −0.01237 | 0.03812 | 54/1,999 |
| Dante, Italian verse | −0.14538 | −0.11342 | −0.03196 | −0.02639 | 0.02301 | 1,144/1,999 |

The positive Latin Δr is driven by negative boundary correlation, not by positive within-line correlation. That differs from the Voynich subset, whose within-line r is positive and much larger. The Italian result is negative under this extraction and matched layout. Neither control reaches the frozen threshold of the Voynich Δr, but two texts cannot establish that the feature is specific to Voynich or to any particular language family.

The plus-one tails for Caesar (0.0275) and Dante (0.5725) describe the two declared conditional randomizations only. They are not confirmatory p-values: adjacent pairs overlap, the sampled lines are clustered in one manuscript, and the control streams are single literary works. The trial also discards Dante’s native verse lines, so it tests its word sequence under Voynich layout, not Italian verse lineation.

## Provenance and reproduction

- Voynich source: `data/transcriptions/eva_zl3b.txt`; SHA-256 `bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc`.
- Latin source: `data/reference_corpora/latin/caesar_de_bello_gallico_latin.txt` (Caesar, *De Bello Gallico* I–IV; Project Gutenberg #218 per the repository identity review); SHA-256 `026e9c30e84e2418936db5784c1857c30780066df0ae724c959846aac75b1e33`. The frozen extraction yields 20,524 tokens.
- Italian source: `data/reference_corpora/italian/dante_divina_commedia.txt` (*Divina Commedia*, Project Gutenberg #1012 per the repository identity review); SHA-256 `76a06f77ea52d4c815f27251fa253ddc8383dfdae49a44065e45a15adec828a6`. The frozen extraction yields 101,998 tokens.
- Script SHA-256: `c0ee13f618e4526b7820cf63e0570a8791cf6e30231796d2ae4f8f224b272ee9`.
- Selected line-ID list SHA-256: `6e4796fb52ea103b6b32889907af2f5579c849ba266448ee37045be7c2e76b93`.
- Results summary SHA-256: `dea883a5c39804bad30b79e5101a2dba450952c17583f0e8e72f089f19298b57`.

Reproduce from repository root:

```sh
node scripts/research/f04_matched_language_controls.js 1999 > research/2026-12-06-f04-language-controls/results.json
node -e "const x=require('./research/2026-12-06-f04-language-controls/results.json');require('fs').writeFileSync('research/2026-12-06-f04-language-controls/selected-line-ids.txt',x.vms.selected_line_ids.join('\\n')+'\\n');delete x.vms.selected_line_ids;require('fs').writeFileSync('research/2026-12-06-f04-language-controls/results-summary.json',JSON.stringify(x,null,2)+'\\n')"
```

No outside code or data was copied. The external F-04 record reports that a similar within-line rhythm also occurs in Kalevala verse; this is consistent with treating the feature as a model constraint, not a Voynich-specific key. The current controls do not reproduce the full genre-matched comparison needed to adjudicate that point.

## Interpretation and next step

This matched control narrows one question: in these two literary texts, with their word order retained but the Voynich P0 line layout imposed, neither matches the Voynich subset’s positive within-line covariance. The test does not determine why; Italian versus Latin, verse versus prose, tokenization, and line layout remain entangled. Next, run direct plaintext-recovery controls with a fixed decoder on held-out Latin and Italian text, then compare any fixed, frozen rule against previously untouched Voynich loci. Do not select or tune a key against the observed F04 statistic.

## Self-Audit

**Target-awareness**: No model parameter or mapping was calibrated to a Voynich metric. The line sample was chosen by SHA-256 line-ID order and slot count only; no word-length values or control outcomes informed selection.

**Feature-destroying implementation**: Source punctuation and native line breaks were intentionally discarded and replaced by a matched Voynich layout. This is fair for the declared layout-conditioned comparison but destroys genre-specific lineation, especially Dante’s verse structure; conclusions about verse behavior are outside scope.

**Extrapolation**: The tested grid consists of one 19,999-slot line sample, one Latin prose source, one Italian verse source, strict line-length matching, and 1,999 conditional shuffles per control. No claim is made about all Latin, Italian, verse, prose, cipher, or Voynich mechanisms.

**Negative-result scope**: Neither of these two controls reached the Voynich subset’s Δr. This is limited to these source passages and this imposed line layout; it does not show that the feature is unique to Voynich or that a language/cipher model cannot reproduce it.

**Control behavior**: I expect the controls under an imposed layout to produce Δr≈0 because the line boundaries are assigned independently of the words; this is a working diagnostic expectation, not a calibrated range. Caesar actually produced Δr=0.04601 (within r=0.00277; boundary r=−0.04323), and Dante Δr=−0.03196 (within r=−0.14538; boundary r=−0.11342), against VMS Δr=0.14923. Caesar is a caution: its positive delta comes from the boundary component and exceeds its own line-composition null in 54/1,999 draws. Since the near-zero expectation cannot be assessed as a meaningful ratio, retain the component results and do not treat Δr alone as a language-versus-cipher discriminator.
