# Naibbe Latin known-plaintext recovery, natural spaces withheld — 2026-12-16

Category: literal recovery. New completed exploratory control (not confirmatory; no EXP ID). No Voynich folios or semantic anchors examined. Following the prior independent enumeration and contextual negative result, this tests a distinct task: predict the actual plaintext, including separately evaluated natural word segmentation, on a different work. Not a reconstruction of Voynich.

## Inputs and provenance
- Naibbe tables: https://github.com/greshko/naibbe-cipher/blob/5145f526b52741a6dca14201147f687e62c7162e/references/naibbe_tables.csv ; Git blob 5cd34fb81d80faf3b4d57dbf1719c05ffde25302 (locally verified), SHA-256 4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec. Upstream code MIT license verified at same revision (blob 6570cbe139bc3530b7d5f6f73d9aa8bc796950e5); original code not redistributed. Greshko (2025), Cryptologia, DOI 10.1080/01611194.2025.2566408. Cipher weighting and exclusion of bigram collisions follow the simplified noncontextual comparator described in https://github.com/kyrian20/voynich-autoexploration/blob/aaf31b50f549b7f987a9c20e24f420c4656b7432/research/2026-12-06-naibbe-context-quires/REPORT.md.
- Training: Vergil, Aeneid, J. B. Greenough ed. (1881), Perseus Project/Tufts University, canonical-latinLit, data/phi0690/phi003/phi0690.phi003.perseus-lat2.xml, Git blob 6f47ddf62b02aeb268f3dd6fca1eb3761e7ca407, lines 1–4000 as retrieved from GitHub connector, SHA-256 b58c6c8dac6bc021914fb3b9936a9ff7123b3a2ff4591ebd42e7a6838e8e0a48. 
- Evaluation: Julius Caesar, De bello Gallico, T. Rice Holmes ed. (1914), Perseus Project/Tufts University, canonical-latinLit, data/phi0448/phi001/phi0448.phi001.perseus-lat2.xml, Git blob 8313007609bcfe2e37ddc1296ff958fc8e1f779f, lines 1–2000 as retrieved from GitHub connector, SHA-256 83e3f032d4100f47fa94253b2e3fc640dd6f1253135ac65476931891c951bef0. 
- Latin edition identity checked in TEI headers and body. Perseus repository README declares CC BY-SA 4.0 unless otherwise indicated (blob dc327f44bde676e16bb63cd223afa922d00045b5); Caesar header explicitly declares same. Attributions: Perseus Digital Library, Tufts University, https://github.com/PerseusDL/canonical-latinLit/ ; https://creativecommons.org/licenses/by-sa/4.0/ . No source text redistributed here; extraction and normalizations are documented in run.js. Content-addressed blobs pin source versions; range hashes identify actual connector slices.

## Protocol
Script frozen before execution in commit 8712063e93e63edf864a293d739ab2cc75293052. Train on first 1500 eligible TEI verse lines, test first 200 eligible TEI p records; exclude inline editorial markup/entities, use normalized lowercase 23-letter alphabet, strip punctuation, normalize j/k/w to i/c/v. Train 9419 words, 55634 letters, vocabulary 4756. Test 5432 words, 32106 letters per seed; 3012 test words OOV in training. Each test record is concatenated without natural spaces BEFORE deterministic left-to-right two-letter blocking (last singleton when odd). Cipher tokens remain delimited; records remain independent. Draw admissible weighted substitutions using weights (20,8,8,8,4,4), independently with replacement per block; exclude concatenations colliding with unigrams. Compare uniform candidate selection, max emission probability selection, and Viterbi combining emission with add-0.5 character bigram LM trained on the separate Aeneid work. Recover natural spaces AFTER letter decoding using unchanged dynamic-programming word-frequency model (20-letter max, 0.99 known frequency mixture, 0.01 unknown-length geometric and char unigram model); also give segmentation the true unspaced plaintext as a diagnostic oracle (not a decoder). No test data fitted, no withheld manuscript data opened. Three fixed seeds 19,2706,20261216; report all. Assert mapping size, source row count, original block presence, length and segmentation round trip.

## Actual execution
First run failed BEFORE scoring: first 2000 lines of training contained only 1105 eligible unmarked verse lines, insufficient for fixed 1500. Training slice SHA-256 0c9c74c8a0f2e0fa552feeb6265d4d8c8b14474256cf0ef2f244716e68ecf5ae. Error: "not enough clean rows". Resolved by increasing training retrieval to 4000 lines from the same blob, without changing script or target sample. Caesar range unchanged. Node v24.24.0, local executor (not GitHub Actions). Command:
```sh
node run.js naibbe_tables.csv aeneid.xml caesar.xml > result.json
node run.js naibbe_tables.csv aeneid.xml caesar.xml > rerun.json
cmp result.json rerun.json
sha256sum run.js result.json
```
Script SHA-256 50318c432e318702c4e4b8001a509e8c1c46869c5a58aacbba240ce796f496a8. Result SHA-256 9d678eb0c034759a7154ec9c4299194494e31ddd2173ef7e8d89686bedac6c94. Second run byte-identical.

## Results
Pooled descriptive counts over three encryptions of the SAME 200 test records; not independent samples. Full per-seed result.json.

| Decoder | Correct letters | Ambiguous blocks correct | Exact unspaced records | Boundary F1 | Exact word-span F1 | Exact spaced records |
|---|---:|---:|---:|---:|---:|---:|
| Uniform | 95579/96318 (99.2327%) | 336/706 (47.5921%) | 345/600 | 63.2780% | 39.2041% | 0/600 |
| Weighted | 95830/96318 (99.4933%) | 461/706 (65.2975%) | 404/600 | 63.2709% | 39.2733% | 0/600 |
| Linguistic | 96248/96318 (99.9273%) | 671/706 (95.0425%) | 566/600 | 63.8030% | 39.9784% | 0/600 |
| True letters oracle | 96318/96318 (100%) | 706/706 | 600/600 | 63.9414% | 40.1409% | 0/600 |

Interpretation: linguistic information improves ambiguous-block recovery across all three seeds; segmentation remains poor even given perfect letters, with no exactly recovered spaced TEI record. This localizes an important bottleneck to the limited segmenter/dictionary (55.45% test word tokens out of vocabulary) under this experimental design, not proof that natural word boundaries are unrecoverable generally. Noncontextual known-key synthetic cipher, not a key search, not historical cipher proof. Punctuation/case/orthographic variants intentionally not recovered. Verse vs prose introduces genre mismatch; lexicon sparse. Same test records across seeds, no statistical independence claimed. Prior historical conditional contextual experiment failed simultaneous structural match; not overridden. Italian still pending, F04 not repeated. Historical EXP and reserved folios unchanged. No translation or linguistic interpretation of Voynich.

Next action: fix a stronger word segmentation protocol before evaluation on DIFFERENT untouched works, using wider Latin training corpus and a held-out development work; then run matched Italian control. Do not select parameters on this test or infer Voynich plaintext from this synthetic result. Prioritize automatic reproduction over repeated combinatorial audits.
