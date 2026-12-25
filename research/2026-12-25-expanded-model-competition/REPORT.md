# Expanded model competition and overlooked 2026 evidence
**Date:** 2026-12-25  
**Status:** source review and repository pinning; independent reproductions pending

This addendum expands the 2026 literature intake beyond the first two newly discovered papers. It focuses on work that materially changes the candidate set, the benchmark, or the way we must parse and validate the manuscript.

## 1. Vitaly Averyanov — *A Workshop Cipher* (highest-priority direct Naibbe competitor)

- Paper I: https://doi.org/10.5281/zenodo.21761191
- Current paper page: https://voynich.site/paper-1-mechanism
- Reported version: v1.2, dated 2026-10-20; paper page updated 2026-07-20.
- Companion Paper II: *Thirty Names per Sign*, https://doi.org/10.5281/zenodo.21761982.
- Replication archive: `voynich_replication_v1.2.zip`, advertised as 43.3 MB, 208 scripts/reports, normalized corpora and claim registries. The direct download was not obtained in this intake; do not claim its code has been run.
- Own scripts and derived corpora are stated to be non-commercial research use; third-party sources retain their own licences. Treat redistribution as disallowed unless exact archive terms are checked.

### Model claimed

A Naibbe-class verbose homophonic cipher with six tables and one-/two-letter plaintext units, using Greshko's 78-card table weights (28:14:11:11:7:7), plus:
- serial reuse of recently used units within a line (λ around 0.22);
- graphotactic selection among K candidate encodings at a word boundary (sandhi);
- spelling noise around 0.1;
- later section-level table dialects and a light anti-repetition rule to address long-range burstiness.

The paper reports a fit to several static properties, homophone twins, line-local seriality and Parisel's four boundary signatures. It explicitly says it has **not recovered the key** and does not claim a decipherment. Its own v1.2 correction matters: the earlier parser lost 3,530 words (9.2%) by mishandling inline IVTFF markers; the revised parser treats every marker as a word break and recomputes corpus-dependent results.

### Why it changes our work

This is the strongest direct published competitor to our Naibbe path. It already proposes the exact family of modifications we were moving toward: local unit reuse, boundary-conditioned choice and spelling noise. Re-implementing only our earlier simple Naibbe inverse would not test this richer family.

The paper also identifies open deficits that become useful falsification targets:
- long-range structure and section/quire-scale organization;
- lexical productivity and growth of the sub-unit inventory;
- limits of a finite prefix/suffix table;
- positional excess of word form within a line;
- whether the model's parameter and table choices generalize to held-out physical folios.

### Mandatory reproduction protocol

1. Obtain and hash the exact v1.2 archive and read its README, number ledger, registries, source provenance and licence.
2. Run its `run_all.sh` unchanged in a clean environment before modifying anything.
3. Re-run only the primary mechanism with fixed public parameters and seeds, then independently implement the generator from the paper.
4. Train/select parameters on a predeclared training partition only; freeze all tables, λ, K, noise and section/quire rules; evaluate on untouched physical bifolia and the second transcription.
5. Score a common joint battery including the Rozanova–Temerev unit/boundary tests, Parisel directional measures, De Stefano reuse/rigidity/entropy/productivity axes, and Morgallet's positional/locality measures once the primary source is obtained.
6. Run a blind inverse on synthetic controls with hidden key/deck state. A forward generator fit is not a successful decryption.

## 2. Carmine De Stefano — *The Generative Frontier of the Voynich Manuscript* (important non-cipher adversarial baselines)

- Zenodo: https://doi.org/10.5281/zenodo.21560144
- GitHub repository: https://github.com/cadeos/voynich-frontier
- Pinned repository commit reviewed: `da5320c47910b9eee54d372e3a68be23bc9639fb` (2026-07-25).
- README describes the paper as CC BY 4.0 and code/artifacts as reproducible. A standalone code licence file was not found at this pinned root; verify the precise code licence before copying or redistributing code.
- Raw transcription is deliberately not committed. The README says to fetch Takahashi IT2a-n from voynich.nu; our `data/transcriptions/eva_it2a.txt` is an extracted IT2a version, but byte-level/record-level identity to IT2a-n is not yet established.

### Key methods and claims

The repository includes executable generators for Cardan grille, faithful Timm, character memory, stroke grammar, two-stage stock+flow and related variants. Its primary validation is training-free with per-folio bootstrap intervals on reuse, rigidity and character entropy, with separate lexical productivity diagnostics. It uses real IVTFF loci as lines, not paragraphs.

Important self-corrections are part of the evidence:
- the earlier claim that its hybrid matched was withdrawn;
- free-character mutation and memoryless grille are rejected by the reported reuse/rigidity tests;
- faithful Timm is a much stronger baseline than the earlier free-character version;
- the stroke grammar reaches three bootstrap axes in the reported run but has a lexical-productivity shortfall;
- stock+flow improves TTR/hapax but its stock size and Zipf exponent are fitted/inputs, and it does not simply pass every independent measure;
- the Parisel four-signature benchmark is shown to be under-discriminating: even a largely unattested Cardan-grille control can pass all four once calibrated to the same grapheme statistics.

The checked-in `validation.json` records 35,387 tokens, 7,400 types, 4,371 lines and 225 folios for its own IT2a parse. It reports real within-1 = 0.4462, lag1 = 0.0416, h2 = 2.343, TTR = 0.2091 and hapax = 0.682. These are source-project outputs, not yet our reproduction.

### What we should do

- Treat `stroke` and `stock_flow` as required non-cipher negative/alternative generators in our model bake-off.
- Independently audit their parser and reproduce the result JSON on a verified transcription.
- Preserve the authors' correction that per-folio bootstrap TTR is biased low by duplicated folios; do not use that invalid TTR interval as a pass/fail test.
- Test the two-stage stock/flow hypothesis on held-out bifolia and compare its complexity/description length against the workshop cipher and Naibbe.
- Separate a successful generator from evidence that the actual manuscript was produced by it.

## 3. Rod Kinnison — positional entropy collapse (2026)

- *The Voynich Manuscript's positional entropy collapse: comparative evidence from languages and ciphers*, Cryptologia, online 2026-09-07.
- DOI: https://doi.org/10.1080/01611194.2026.2697318

The study reports folio-separated character-level comparisons of natural, constructed and cipher controls, including bigram/trigram bits per character, higher-order gain, within-word positional cross-entropy and local edit overlap. It reports that a verbose substitution cipher can reproduce the positional profile. This is a useful independent positive control, but not a decoding result.

Critical sensitivity to test: EVA character strings are not the same as EVA glyph units. Multigraphs such as ch, sh, cth, ckh, cph and cfh can reverse or materially change positional-entropy signs. Every positional entropy result must therefore be repeated under character, EVA multigraph-as-glyph, Currier and v101 conventions.

## 4. Parisel and boundary-direction tests

- *Evidence of Layered Positional and Directional Constraints*, arXiv:2604.19762.
- *A Quantitative Confirmation of the Currier Language Distinction*, arXiv:2604.25979.

These remain useful benchmark papers, but their signatures must be treated as descriptive constraints, not proof of reading direction or a unique cipher family. Averyanov and De Stefano both report generators that pass several Parisel signatures; De Stefano shows that a Cardan-grille control can pass the four-signature threshold while being largely unattested. We must therefore score the joint battery, not a single directional statistic.

## 5. Morgallet (2026): three external Naibbe-class constraints — source acquisition pending

Averyanov's paper reports an external audit by Morgallet using folio-held-out tests, paired nulls and multiplicity correction. It reports three quantities not reproduced by fixed-table Naibbe or Averyanov's expanded stack:
- sub-unit inventory growth exponent (manuscript about 0.618; the reported Naibbe-class stack about 0.236);
- locality of word forms within a page;
- positional excess of word form within the line.

The cited manuscript-level values include Currier B β = 0.618, page-locality +0.0246 and within-line positional excess +0.0104; bare Naibbe is reported at β = 0.224 and locality +0.0018. These are **secondary reports from Averyanov's paper**, not independently verified Morgallet data. Locate the primary paper, code, null construction and held-out partition before relying on them.

If verified, these become high-priority blind tests: a Naibbe-derived model must predict them on held-out physical folios without adding a free position table.

## 6. Other important 2026 sources to retrieve

- Carlos Rodríguez Morales, *Does page similarity reveal quire structure? A controlled test of the reordering procedure proposed for the Voynich manuscript*, Zenodo preprint, 2026-10-27: https://zenodo.org/records/23688173. It tests the page-similarity reordering procedure on known-order medieval books, not the Voynich itself. The reported gain used to choose orders can occur under shuffled pages; this weakens the inference from similarity gains to a proposed reading sequence, not the physical bifolium hypothesis itself.
- Keito Yoshida, *Convergent Physical-Bifolio Structure and Long-Range Model Failure in the Voynich Manuscript*, 2026-08-12, repository: https://github.com/seeton/Voynich-public. Important for physical-bifolio holdouts and separating within-bifolio coherence from proposed reading order.
- F. S. Huffnagle, *Replication of line-bounded word-edge coupling in the Voynich manuscript across transcriptions, scribes and glyph conventions*, OSF registration DOI: https://doi.org/10.17605/osf.io/bc5zr. Treat as a preregistration until its registered protocol and subsequent results are retrieved.
- Jefftopia, *How was the Voynich text made?*, Draft 2 (2026-12-07): https://jefftopia.github.io/voynich-study/paper.html. The author discloses AI-led analysis and says the held-out pages were not unseen; code/data remain private because third-party transcription reuse terms were not checked. Its withdrawal ledger is useful as an audit checklist, but it is not an independently reproducible result yet.
- Nicolas Turenne, *A Generative Grammar Underlying the Voynich Manuscript, the Pastiche Hypothesis*, arXiv:2609.20835. Treat multimodal botanical alignments and phonetic suggestions as exploratory until blind controls and independent replication are available.

## 7. Revised research priority

**P0 — Parser and boundary integrity.** Compare our IVTFF readers against Rozanova–Temerev v1.2, Averyanov v1.2 and De Stefano's real-line parser. In particular, test every inline marker (`<%>`, `<$>`, `<!...>`, `<->`) as a boundary/annotation according to its exact semantics. Publish mismatched loci. This is urgent because one published model lost 9.2% of words through marker handling.

**P1 — Replicate the Rozanova–Temerev space/unit analysis.** The pinned workflow is now in the repository; its first execution is underway. Do not interpret it until the complete run and artifact hashes are available.

**P2 — Reproduce the two strongest competing generators.** Run Averyanov's Naibbe+reuse+sandhi+noise model and De Stefano's stroke/stock-flow models from pinned source archives. Use matched token/line budgets and identical held-out physical bifolia.

**P3 — Extend Naibbe inverse to the richer mechanism.** Hidden deck state, candidate-choice boundary layer, local unit reuse, spelling noise, uncertain separators, multi-glyph segmentation, section/quire-level table dialects. Keep each component ablated and evaluate blind synthetic plaintext controls first.

**P4 — External hard constraints.** Acquire Morgallet's primary audit, Kinnison's full methods/data, Huffnagle registration, and the Yoshida/ Rodríguez Morales codicology datasets. Run all with identical physical holdouts and multiplicity correction.

**P5 — Blind plaintext recovery.** Only after P0–P4 controls pass: freeze language/corpus/model choices, reserve folios, hide keys and plaintext, and report letter, unit, boundary and word recovery separately.

## 8. Current evidence status

- Rozanova–Temerev archive: pinned; corpus record-line identity with our ZL3b confirmed; full space-sensitivity run underway.
- Averyanov workshop cipher: primary paper reviewed; v1.2 archive not yet acquired or executed.
- De Stefano generators: repository and output JSON reviewed at pinned commit; independent reproduction not yet run.
- Kinnison: bibliographic record and abstract reviewed; full data/code reproduction pending.
- Morgallet: secondary report only; primary source unresolved.
- No new Voynich plaintext recovered.


## 9. New parser finding: IVTFF drawing interruptions are word spaces

The official IVTFF 2.0.2 specification (08-07-2025), §§6.6–6.7 and Table 11, explicitly defines both `<->` and `<~>` as word spaces where a drawing interrupts the text. They must be treated as separators; they are not generic removable comments. By contrast, `<!...>` is a free textual comment and `<%>`/`<$>` mark paragraph starts/ends.

A code-level check of the pinned Rozanova–Temerev archive found that its imported `strip_markup()` currently applies `re.sub(r'<[^>]*>', '', s)` to all tags. This deletes `<->` and `<~>` without inserting a separator, joining the text on either side. The reproduction workflow now keeps two arms:
- exact upstream parser, unchanged;
- IVTFF-spec-preserving arm, replacing `<->` and `<~>` with a word separator before stripping other markup.

Independent count on our ZL3b source (which matches the archive's 5,385 locus records byte-for-byte):
- exact upstream parsing: 3,950 usable paragraph lines, 32,747 tokens;
- IVTFF-space-preserving parsing: 3,951 usable paragraph lines, 33,469 tokens;
- difference: +722 tokens and +1 usable line;
- source contains 758 `<->` and 6 `<~>` markers.

These are parser-sensitivity counts, not a claim that every marker is a distinct semantic word. The spec defines a boundary; whether a drawing-interrupted boundary should be pooled with confident periods or uncertain commas remains a separate modelling choice. We must report all three classes separately and compare both the paper's original parser and the specification-compliant parser. Until the paired runs finish, no headline result from the upstream script is accepted as fully replicated.

This is also a warning for our own Naibbe pipeline: do not flatten markup before extracting word-boundary evidence. Preserve locus, page, quire, paragraph, separator class and the raw span so every token can be traced back to the transliteration.


## 10. De Stefano parser audit — an additional reproducibility issue

We inspected the pinned `voynich_mechanism/data.py` rather than relying only on the paper summary. Its `_line_words()` removes `<%>` and `<$>`, then splits only on periods. It does not preserve the IVTFF word-space semantics of `<->`/`<~>`. Its `parse_loci()` also accepts every locus whose ID matches a folio/line pattern, without checking the locus type. IVTFF distinguishes P paragraph lines from L labels and C/R circular/radial text; the latter should not silently enter a line-position benchmark.

### Exact count check on our local IT2a extraction

The file is `data/transcriptions/eva_it2a.txt` (header says extracted from `LSI_ivtff_0d.txt`). Its byte identity with the upstream `IT2a-n.txt` requested by the README is not yet verified, so this is a parser stress test on our local version, not a full replication.

- Pinned parser logic reproduces the published summary exactly: **4,371 eligible loci, 35,387 tokens**.
- That file contains **875 `<->` drawing-space markers** and no `<~>`. Under IVTFF semantics, preserving these as separators yields **4,389 eligible loci, 36,955 tokens** (+1,568 tokens, +18 eligible loci).
- The pinned parser does not filter locus type. The source has 4,118 P-type loci (P0 3,884; P1 72; Pb 123; Pc 17; Pr 12; Pt 10) and 1,097 non-P loci (labels plus circular/radial text). Of the P records, 4,083 pass the two-token filter and contain 32,924 tokens under the pinned logic; preserving drawing spaces gives 4,090 lines and 34,384 tokens.
- Restricting to P0 alone gives 3,875 eligible lines / 31,927 tokens under the pinned logic, versus 3,881 / 33,380 when drawing spaces are preserved.

The two-token filter removes many single-word labels, but it does not prevent multiword labels or circular/radial loci from entering the model's "line" collection. These are not necessarily invalid text data; they are different physical/layout strata and must be analysed separately. For any line-position claim, report all-locus, P-only, and P0-only results. For a general text-generation claim, retain the other types as separate strata rather than mixing them into a single line sequence.

**Implication:** do not take De Stefano's published validation JSON as a fully reproduced result until (a) the exact IT2a-n source is pinned and compared, (b) `<->` is represented as a drawing-interrupted word space, and (c) the locus-type inclusion policy is made explicit and re-run. This does not invalidate the proposed stroke or stock-flow generators; it narrows what their current validation can establish.
