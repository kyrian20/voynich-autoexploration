# External evidence update: Naibbe copy-transform overlap and order sensitivity — 2026-12-30

Status: literature audit and protocol update only. NOT a new experiment, NOT an independent replication, and NOT a Voynich decipherment. No EXP ID assigned.

## Public source checked on 2026-12-30

Petr Chunaev, “Unsupervised Copy-Transform Rule Mining for the Voynich Manuscript: Quantitative Comparison with Natural-Language Baselines,” arXiv:2612.21159, submitted 2026-12-13:
https://arxiv.org/abs/2612.21159

The paper includes a Naibbe ciphertext corpus taken from Greshko's reference implementation (34,764 tokens). This is important because it tests a known Latin-to-Voynich-like cipher with a copy-transform scoring method, rather than treating all cipher-like structure as an abstract possibility.

## Findings relevant to our project

1. Naibbe shares two copy-transform features previously considered potentially diagnostic of Voynichese:
   - Held-out edited-copy responsibility: 0.309 at character Markov background order 2 and 0.300 at order 3.
   - Medial edits carry the largest share of fitted edit weight.
   Therefore, neither edited-copy responsibility nor medial-edit concentration alone separates Voynichese from a Naibbe-style encipherment.

2. A more promising contrast is sensitivity to word-order perturbation in the paper's selected configuration:
   - Naibbe full-score gain matched/exceeded by 42/199 token shuffles, 35/199 block shuffles, and 128/199 token-Markov surrogate draws.
   - Unrestricted Voynich EVA, v101, and Timm generator: zero exceedances in the corresponding comparisons.
   - At order 3 the qualitative pattern persists.
   - Crucial caveat: under segment restrictions, most block shuffles reach the Voynich gain; counts are conditional on selected settings and do not directly test corpus differences or distinguish every cipher from every generator.

3. The paper's own limitations matter: the objective is an explanation score, not a normalized token likelihood; source-specific search-window and smoothing settings confound pure corpus comparisons; there is one Naibbe cipher and a limited language/edition sample; the rule family covers only one contiguous insertion/deletion/substitution plus exact copy. The authors explicitly state that meaning, intent and authorship remain unresolved.

4. This means our Naibbe inverse work and the copy-transform line of research should be joined only as a *diagnostic benchmark*: use the exact same frozen order-perturbation statistic on (a) Voynich line/segment-preserving partitions, (b) Naibbe ciphertext generated from independent Latin/Italian texts, and (c) natural-language and procedural controls. Do not treat Naibbe's shared local edits as proof of the Voynich cipher hypothesis.

## Relation to our existing Sallust inverse pilot

The 2026-12-29 Sallust report (commit a4458ab9001bcef488f0f96f9b713dd9dcc3338e) already establishes a useful synthetic cross-author positive control:
- Caesar training, Sallust held-out; 10 Sallust sections, 1,242 letters, 224 words.
- 78-card Naibbe, upstream revision 5145f526b52741a6dca14201147f687e62c7162e; context reference aaf31b50f549b7f987a9c20e24f420c4656b7432.
- Under 25% deletion + 25% insertion of ciphertext spaces: LER uniform 0.761, cryptographic 0.073, Caesar-trained language 0.016; exact lines 0/30, 1/30, 14/30.
- At zero space noise, all methods recover 30/30 letter lines, but word-boundary F1 is only 0.737 and WER 0.585. At 25%+25%, language word-boundary F1 is 0.639 and word-span F1 0.441; WER 0.609.
- Noise rates are supplied to the inverse, not estimated blindly; deck evolution is not inferred; three seeds reuse the same ten Sallust passages. The corpus derivative's explicit licence statement was not found in the inspected workflow.

This pilot is not evidence that Voynich encodes Latin. It shows a known synthetic Naibbe channel can be inverted cross-author for letters, while word segmentation remains a bottleneck.

## New falsifiable next step

Before adding more language corpora or changing inverse weights:
1. Implement a frozen order-perturbation battery using one common scoring configuration and identical token/segment handling.
2. Evaluate independently generated Naibbe ciphertext from the existing frozen Caesar→Sallust split and a second independent plaintext/work only after its edition, revision, licence and SHA-256 are verified.
3. For each corpus, report observed gain and full null distribution for token shuffle, line/block shuffle, and token-Markov surrogates, with both unrestricted and segment-restricted variants. Use at least 1,999 draws (the paper uses 199; ours should improve resolution), deterministic seeds, and report effect sizes/Monte Carlo intervals.
4. Keep line and paragraph barriers; never concatenate across them. Pre-register whether primary endpoint is the difference between observed score and each null, not an after-the-fact ranking of p-values.
5. Freeze all parameters on known synthetic controls, then run the same code on Voynich without tuning. This is a mechanism test, not a plaintext recovery test.

## Other public update

Per E. Kummervold, arXiv:2612.17262 (2026-12-10), proposes a two-dimensional combinatorial/layout model and reports blind-page validation. This is a preprint claim, not independently reproduced here. Its central competing prediction—word-distinguishing slots are overwritten/truncated by page layout—makes layout-aware masking a useful rival control, but it should not be accepted without a code/data audit and independent reproduction:
https://arxiv.org/abs/2612.17262

The established primary record remains Yale Beinecke's description: the script and author are unidentified and the manuscript is undeciphered:
https://beinecke.library.yale.edu/beinecke/collections/beinecke-cipher-voynich-manuscript

## Provenance and execution status

- Existing Naibbe Actions workflow: .github/workflows/naibbe-sallust-full-inverse-noise.yml. It has workflow_dispatch and a push path filter; its latest known scientific run is #4, ID 52417556425, SUCCESS, on commit e01bbcdae26f24a6321b8ed88d905f13a648e890.
- The latest repository-wide scheduled research run #119 (ID 52612015976) is SUCCESS but runs EXP-590/593/622/623 and F04 audit, not the Naibbe inverse. The latest Voynich Check runs #2000 and #2001 also passed, but are CI checks, not scientific runs.
- The connected GitHub toolset in this session exposes read/write repository and workflow-run inspection actions but no workflow_dispatch action. Therefore no new Naibbe run was dispatched in this cycle; do not mislabel a push-triggered CI check as a Naibbe experiment.
- No EXP ID assigned; this document is a literature/protocol memo only.
