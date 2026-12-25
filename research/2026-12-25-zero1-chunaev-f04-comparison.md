# External comparison: ZERO1 adjacent-word model and Chunaev copy-transform mining

Date checked: 2026-12-25
Status: literature audit and protocol proposal; not an EXP and not a decipherment.

## Sources and versions

- ZERO1, *What does the text of the Voynich Manuscript resemble? Adjacent-word similarity, a generative model, and a control experiment using the same search tools*, paper version dated 2026-12-19: https://projectzero1.xsrv.jp/paper.html
- Petr Chunaev, *Unsupervised Copy-Transform Rule Mining for the Voynich Manuscript: Quantitative Comparison with Natural-Language Baselines*, arXiv:2612.21159, submitted 2026-12-13: https://arxiv.org/abs/2612.21159
- Simone Systems Research status page, reviewed 2026-12-11: https://simoneresearch.com/research/voynich/state/
- Yale Beinecke MS 408 description: https://beinecke.library.yale.edu/beinecke/collections/beinecke-cipher-voynich-manuscript

## Findings that materially change our next tests

### ZERO1 (paper version 2026-12-19)
The study uses ZL3b paragraph text (206 pages, 34,859 words), counts ch/sh/cth/ckh/cph/cfh as single glyphs, and compares multiple natural-language, historical, recipe, Naibbe, and nonsense controls. It reports:
- Identical / one-glyph-different adjacent words are elevated against within-page shuffling (1.28x / 1.24x), but are close to chance against a within-line shuffle. This indicates much of the apparent adjacency effect is due to line/paragraph clustering.
- A glyph-sequence generator with copying from recent lines reproduces many surface statistics, but required word-shape tables fitted to the manuscript.
- Under its classifier yardstick, one-night search on meaningful Latin reached comparable discrimination difficulty; one-night search on Naibbe ciphertext became harder to distinguish than the manuscript model. This is not evidence that the Voynich is Latin or Naibbe: the paper explicitly says the yardstick does not separate meaningful from meaningless text or ciphertext from other text.
- Adding previous-word links and line-position features makes all models easier to distinguish; line-initial endings and second-word beginnings remain diagnostic.
- The paper says there is no conclusion about whether the manuscript has meaning.

### Chunaev (arXiv:2612.21159, 2026-12-13)
- Reports edited-copy weight 34.7% (EVA) / 24.5% (v101), versus 1.5–8.9% in eleven natural-language texts; word-internal edits 49.6% / 48.1%, versus at most 14%.
- Reports that Naibbe-encrypted Latin shares both copy-transform patterns, so these patterns alone do not discriminate procedural copying from this cipher family.
- EVA and v101 are two transcriptions of the same strokes, not independent replications; stroke encoding is derived, not independent.
- Surrogate models sometimes match the manuscript's bigram score; this constrains simple alternatives but does not establish semantic content.

### Simone status (2026-12-11)
- F-04 is stated narrowly: long words neighbor long words within a line; effect stops at line breaks.
- The page explicitly says it does not identify a mechanism and that no reading is verified; the team's checks are AI-directed and not formally reviewed externally.
- Their own reported tests of several period cipher variants failed their structural checks. Treat as a useful external report, not independent public replication.

## Consequence for F04 and Naibbe

Do not treat adjacency, local copy-transform weight, or word-shape fit as a language/meaning signal. Naibbe can share copy-transform signatures; ZERO1 also shows that layout-aware classifiers and within-line controls materially change apparent adjacency.

The next falsifiable test should preserve the existing F04 barrier/continuity corrections and compare:
1. observed long-word/short-word composition across adjacent positions within the same line;
2. a vertical dependency statistic at fixed line positions across adjacent lines;
3. controls shuffled within folio and section while preserving each line's word count and position;
4. matched Latin controls (one training author, a different held-out author) and Naibbe ciphertext with the same layout;
5. separate metrics for within-line composition, between-line vertical dependence, line-initial and second-word effects.

Pre-register the statistic, permutation scheme, exclusions, and held-out pages before scoring. Never use manuscript images as known plaintext. Do not adjust on Cicero. Preserve negative results. Do not count this literature audit as an experiment.

## Operational note

The GitHub-connected read-only fetch confirms the latest repository Actions run at this check is run 51747845824 (completed success, commit 94c9d4671f7c601199311025c6a64668d08ee715). The latest master commit is 9fc2b4cee5646d925128da7ab6ea2edcfc6523a5; the research branch head before this note is be8e6967ad8d25f15e3ddc0476fc729b8ddeab5a. The connected GitHub tool available in this session supports repository reads and contents commits, but exposes no workflow_dispatch action. No new Actions run is claimed here.
