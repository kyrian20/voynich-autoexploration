# Chunaev replication — source and input audit (2026-12-25)

## Scope of this checkpoint

This checkpoint advances the replication from a proposal to a verified input/source inventory. It is **not** a numerical replication and does not claim to reproduce Chunaev's headline results.

Primary paper: Petr Chunaev, arXiv:2612.21159v1, submitted 2026-12-13:
https://arxiv.org/abs/2612.21159

## Verified repository inputs (master)

GitHub Contents API inventory of `data/transcriptions/` on 2026-12-25 returned these committed files:

| Representation | Path | Git blob SHA |
|---|---|---|
| ZL3b EVA | `data/transcriptions/eva_zl3b.txt` | `2a4533ab9bdfa85db9bad602d590978953055df1` |
| IT2a EVA | `data/transcriptions/eva_it2a.txt` | `4d6d3f2537b1f507a257529b49c94af7d6e03446` |
| v101 Claston | `data/transcriptions/v101_claston.txt` | `a9c646841de5a704bc72b8afd690020465d24efa` |
| ZL3a | `data/transcriptions/zl3a.txt` | `fe09c6a2f7fbc9649eecbe0c97147e00a3a86934` |

These are Git blob identifiers, **not SHA-256 checksums of the downloaded file bytes**. Before execution, compute and record byte-level SHA-256 values from the exact files consumed by the runner. EVA and v101 are alternate representations of the same manuscript, not independent manuscript samples.

The experiment register `research/EXPERIMENT_REGISTER.md` records unresolved historical EXP-number collisions and explicitly says not to allocate a new EXP number until the master historical index is reconciled. This checkpoint therefore has no EXP identifier.

## Method details confirmed from the paper

The paper describes an EM-style, target-conditioned scoring procedure:
- For each target token, candidate source-token/rule pairs are mined within a configured window.
- Candidate explanations are scored against a character Markov background.
- Responsibilities allocate each target's score among the background and candidate copy/transform explanations.
- Updates estimate the copy gate, rule weights, distance kernel and background counts.
- Rule weights use a complexity-weighted pseudo-count smoother; the reported objective is explicitly **not a normalized likelihood**, and monotonic ascent is not guaranteed.
- The method uses a coarse/fine emission-floor schedule and candidate pruning.

Consequently, a simple count of near-duplicate words or a generic LCP/LCS scan would **not** constitute a reproduction of the paper. The independent implementation must match candidate generation, edit compatibility, background scoring, update schedule, pruning and held-out evaluation before headline percentages can be compared.

Paper sections inspected include the EM-style inference and regularization description (Section 3.6–3.7) and the fitted gate / held-out responsibility discussion (Section 5.5). The reported BO=2 training gates are approximately 0.725 for EVA and 0.663 for v101; these are reference checks, not targets to tune toward.

## Immediate implementation gates

1. Obtain and pin the full v1 paper source/PDF and extract the complete definitions in Sections 3–4 and appendices C onward, including all candidate-generation and emission equations.
2. Confirm whether author code/data are publicly linked. If not, label the work an independent reimplementation, not an exact reproduction.
3. Build unit tests for the edit signature (exact, prefix, medial, suffix, insertion, deletion, substitution), candidate-window boundaries and Markov background probabilities.
4. Parse the IVTFF-derived corpus into immutable records retaining folio, paragraph, line, Currier class and uncertainty/space metadata. Do not silently equate every printed blank with a certain word boundary.
5. Freeze a shared parameter configuration before comparing Voynich, natural-language, Naibbe and synthetic controls. Keep the paper's source-specific configuration as a separate faithful-reproduction track.
6. Split discovery, tuning and held-out evaluation by contiguous folio groups; prohibit candidate edges across folio/paragraph/line boundaries in the primary conservative analysis. Report wider-window variants separately.
7. Only then run and publish results with code revision, input SHA-256, configuration, seed, logs and per-source held-out metrics.

## Interpretation guardrail

Even if the copy-transform mass is reproduced, it establishes only a pattern under a particular scoring model and tested controls. It does not identify historical copying, token semantics, language, cipher, authorship, intention or plaintext. Chunaev's abstract itself reports that Naibbe shares both copy-transform patterns, which makes the effect non-specific to the Voynich.

## Status

- [x] Repository and permission check: repository is accessible with push permission.
- [x] Existing transcription inventory and Git blob IDs verified.
- [x] EXP register checked; no new EXP number assigned.
- [x] Core methodological warning verified: objective is not a normalized likelihood.
- [ ] Byte-level SHA-256 and exact parser/metadata audit.
- [ ] Full equation/appendix extraction and implementation.
- [ ] Unit tests and synthetic positive/negative controls.
- [ ] Held-out multi-corpus execution.

This checkpoint is an audit artifact only. No scientific result is claimed.


## Critical source-code discovery and correction (2026-12-25)

The paper's Data and code availability statement points to the author's implementation and retained artifacts:
https://gitlab.com/aipetr/markov_rule_mining

The linked GitLab project could not be inspected through the connected GitHub repository interface in this session. Its existence is verified by the paper, but its contents, license, commit, and executable reproduction instructions are **not yet verified**. Do not describe the implementation as independently reproduced until that repository is inspected and pinned.

### Important corpus correction

The paper does **not** use the repository's preferred ZL3b EVA file as its primary EVA source. Appendix D explicitly identifies ZL release **3a**, IVTFF 2.0, EVA, with 39,131 final tokens. The local project manifest identifies:
- `data/transcriptions/zl3a.txt` as ZL3a (blob `fe09c6a2f7fbc9649eecbe0c97147e00a3a86934`).
- `data/transcriptions/eva_zl3b.txt` as ZL3b (blob `2a4533ab9bdfa85db9bad602d590978953055df1`), a different release.

Therefore the earlier statement that ZL3b was the paper-matched EVA input was incorrect. For a faithful reproduction, use ZL3a, and keep ZL3b as a separately labelled sensitivity analysis. The paper's v101 source is GC release 2a; verify that the local `v101_claston.txt` is byte-for-byte/source-version compatible before treating it as the same input.

### Further methodological finding

The paper's own introduction states that the headline unrestricted comparison is not the whole result: in the segment-partitioned comparison, **only EVA** retains the reported contrast against natural-language baselines. Its unrestricted headline EVA/v101 fits permit candidate windows to cross folio and paragraph boundaries, which the paper itself lists as a limitation. The primary independent test should therefore be conservative and boundary-respecting, with unrestricted results reported only as a comparability appendix.

The paper's Appendix D also shows consequential normalization choices:
- EVA treats sequences such as `ch` and `sh` as multiple transcription characters, not atomic glyph units.
- Bracketed readings systematically take the first alternative; question marks are removed; several IVTFF metadata and annotation types are filtered.
- v101 preserves case and a larger symbol alphabet.
These policies must be implemented and unit-tested exactly before any result comparison. The repository's parser manifest describes a newer ZL3b-oriented workflow and is not by itself proof that the paper's ZL3a cleaning is matched.

### Updated status

- [x] Located author code/data repository from the paper.
- [x] Identified and corrected the ZL3a vs ZL3b source mismatch.
- [x] Identified a key sensitivity: segment-partitioned contrast is reported only for EVA.
- [ ] Inspect and pin the author's GitLab repository, license, commit and retained artifacts.
- [ ] Verify local v101 source/version and byte-level SHA-256 for all exact inputs.
- [ ] Reproduce Appendix D token counts (EVA 39,131; v101 40,767) before modelling.
- [ ] Implement exact candidate mining/EM and verify synthetic-control recovery.
- [ ] Run conservative segment-partitioned analysis first; unrestricted comparison second.

This correction supersedes the earlier suggestion in this file that ZL3b is the paper-matched primary EVA input.


## Algorithm specification extracted from the paper (2026-12-25)

The full paper text was inspected for Sections 3.3–3.8, 4.1–4.3 and Appendix C/D. This is now sufficiently detailed to write conformance tests before fitting:

- **Candidate search:** for each target, inspect the preceding (W) tokens; discard length differences above ED; exact copies bypass the q-gram filter; otherwise require character-bigram Jaccard ≥ 0.15; use LCP then non-overlapping LCS to define one contiguous edit block; reject when max(deleted length, inserted length) > ED or their sum > BL.
- **Position class:** beginning if LCP=0; middle if LCP>0 and LCS>0; end if LCP>0 and LCS=0. This deterministic alignment is a convention, not a claim about historical editing.
- **Score:** background plus a copy sum over compatible source-rule pairs; the source recency kernel is exponential and normalized over distinct compatible source positions, not all preceding tokens.
- **Character background:** BO=2 or 3, alphabet fixed from the comparison sample including held-out characters, additive character pseudocount 0.25.
- **Fitting:** EM-style responsibility updates; Beta(1,1) smoothing for copy gate; Dirichlet-style rule smoothing with total pseudo-mass 0.5 and complexity weights exp(-lambda * edit length); distance half-life regularizer centred at 50 tokens, log-scale width 1, bounded [2,500]; two stages with emission floors 1e-2 then 5e-4; at most 25 iterations per stage; convergence threshold 1e-4 log score per token; pruning between stages and after final fit.
- **Candidate score compatibility, initialization, rule-length definitions, parameter boxes, selected W/ED/BL/lambda and thresholds** must be extracted from the complete appendices and/or verified against the author's code before coding a faithful replica. Do not fill missing settings by guesswork.

### Paper's own validation limitations that our protocol will strengthen

The paper says source-specific configurations are selected on selection blocks; for sources above the cap, held-out samples are assembled from deterministic evenly spaced 5,000-token blocks, so some evaluation tokens may have contributed to configuration selection. Its unrestricted Voynich analysis permits candidate windows to cross folio and paragraph boundaries. The surrogate comparisons use selected configurations without repeating selection, and zero exceedances among 199 draws are not zero tail probability. Its bootstrap intervals omit uncertainty from initial rule discovery. These are explicit reasons to add a genuinely disjoint folio-level discovery/tuning/test split, rerun selection inside null replicates where feasible, and report rule-discovery uncertainty separately.

### Reproduction target order

1. **Conformance first:** exact Appendix D counts: EVA 39,131 and v101 40,767; source versions ZL3a and GC2a respectively.
2. **Algorithm unit tests:** LCP/LCS signatures, q-gram filter, source-window edge conditions, score normalization, responsibilities summing to one, and parameter-update invariants.
3. **Positive controls:** reproduce embedded-rule generator recovery before Voynich comparisons.
4. **Negative and comparator controls:** natural language and Naibbe, with identical frozen configurations in a shared-parameter comparison; paper-selected configurations remain a separate reference track.
5. **Primary conservative analysis:** split by folio groups and prohibit candidate links across folio, paragraph and line boundaries; report EVA and v101 separately. A line/paragraph-only restriction can be a secondary sensitivity because the manuscript's line structure may itself be relevant.
6. **Secondary paper comparability analysis:** reproduce unrestricted settings, clearly labelled as boundary-crossing and not the strongest independent test.

The paper itself recommends shared configurations, exact-copy-only comparisons, normalized source-selection models, and blocks longer than the search window as future work (Section 8). We should implement these as explicit robustness checks, not conflate them with exact reproduction.


## Parser implementation checkpoint (2026-12-25, follow-up)

A first local parser pass was attempted directly against the committed source files. It is **not yet conformant** and its token counts must not be used as experimental inputs:

- The v101 file contains ordinary text-line identifiers such as `<67r1.1>`, plus non-running-text panel identifiers such as `<57v.outer_ring>`, `<66r.glyph_column>`, and label/ring material. A parser that assumes only `<1r.1>`-style identifiers silently drops later folios and/or admits non-text panels. This was the cause of an initial undercount; the corrected identifier pattern alone did not yet reproduce the paper's 40,767 tokens.
- EVA lines contain several nested IVTFF constructs (e.g. paragraph/line markers, doodle annotations, correction/mark annotations, bracket alternatives and positional codes). A simple regex pass produced a count that differed from 39,131, so it is rejected as a reproduction.
- Source blobs re-fetched from the project branch remain identical to the inventory in this report: ZL3a `fe09c6a2f7fbc9649eecbe0c97147e00a3a86934`; v101 `a9c646841de5a704bc72b8afd690020465d24efa`.

The next implementation step is a stateful IVTFF parser, not another permissive regex: recognize only documented running-text record identifiers, parse the record payload separately from its metadata, explicitly classify panel/label/ring records, and add fixture tests for every Appendix D construct before checking the two published counts. Until both exact counts (39,131 and 40,767) pass, the parser is not approved for copy-transform experiments.

## Access attempt: author's implementation

The paper's data/code statement points to `https://gitlab.com/aipetr/markov_rule_mining`. A direct fetch attempt through the available web route returned an access failure. This does not establish that the GitLab project is private or unavailable generally; it only means this session has not inspected its files, commit history, license, or retained artifacts. No claim of source-code reproduction is made.
