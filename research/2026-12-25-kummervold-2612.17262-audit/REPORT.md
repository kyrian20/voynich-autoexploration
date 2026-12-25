# Critical audit: Kummervold (2026), combinatorial grammar without lexical conservation
**Source:** Per E. Kummervold, arXiv:2612.17262v2, revised 21 Dec 2026  
**Primary PDF:** https://arxiv.org/pdf/2612.17262  
**Supplementary information:** https://arxiv.org/pdf/2612.17262 (pages 29–40 in the combined PDF)  
**Review status:** Full main text and methods reviewed; reproduction bundle not yet acquired; no independent numerical replication yet.

## Why this paper changes our research priorities

This is a major adversarial alternative to both Naibbe and ordinary self-citation. It argues that Voynichese is a rule-governed visual composition system rather than a message-preserving cipher. The paper claims that 36 whole-stroke signs can be grouped into 11 functional classes and arranged as a 24-link planar transition topology. It further claims that physical page layout causes systematic overwrites and truncations of word-distinguishing slots, and that cross-line sequential dependence resets at every paragraph-internal line break.

The paper's reported results are substantial:
- 91.9% of within-word bigram mutual information retained at 11 classes; 88.1% frozen on 22 blind pages.
- A 24-link planar walk accounts for 98.3% of recurring vocabulary on 27 validation pages and 97.8% on 22 blind pages after stated orthographic rules.
- A position-blind classifier labels 68.4% of validation words as direct walks, 21.2% as uniquely recoverable modifications, 5.2% as ambiguous collisions and 2.4% as exitless partial walks; 2.9% unresolved.
- Reported boundary effects include strong top-line p/f plume enrichment, line-final -m/-g curls near the right margin, left-margin opener anti-duplication, and incomplete walks before illustration outlines.
- Word-boundary mutual information is strong within unbroken lines but reported indistinguishable from within-page shuffle null across paragraph-internal line wraps (pooled blind/primary line-break Z near zero).
- In its common ten-metric comparison, the published Naibbe sample matches some compression and planar-acceptance metrics but differs strongly on interior PPMI and within-line carryover magnitude. Timm–Schinner reproduces several margin effects but has the wrong sign for the left-margin lag and much weaker within-line coupling.

These results directly challenge our assumption that the main task is simply to invert a verbose homophonic cipher. They do not prove that no plaintext exists, and the article itself explicitly leaves open isolated labels, non-Voynich additions and ultra-sparse steganography.

## Critical methodological points we must preserve

1. **The main structural unit is STA1 whole-stroke, not EVA characters.** The paper uses RF1b/STA1 v1.03 with 36 atomic whole-stroke types and checks invariance against EVA and v101. Our current ZL3b/IT2a data are EVA-style. Reproducing the 11-class topology from EVA alone would be a different experiment and may merge or split the wrong pen complexes.
2. **The reported 125-page reserve is not the same as the 22-page blind set.** The paper describes 79 open pages, a 22-page one-shot blind evaluation and 125 pages left unopened. We must not claim to validate against the 125 pages unless the sealed partition, access guards and source archive can be independently verified.
3. **The open set is not random.** The 52 discovery pages are the longest prose pages, while the 27 validation pages are shorter/illustrated. This is a declared design, but length and genre are coupled to the split. Our reproduction must use the exact split first, then an independent folio-stratified split as a separate sensitivity.
4. **The strongest physical claims depend on image coordinates and word boxes.** We cannot reproduce layout-driven overwrites from a plain EVA corpus. Need the exact voynichese XML alignment, scans, image preprocessing and reader adjudication.
5. **The 11-class topology is partly an inferred abstraction.** The article acknowledges that the planar diagram is not evidence of a surviving physical wheel. We should test the class mapping and topology on an independently sourced STA1 transcription and alternative transcription witnesses.
6. **Cross-line reset is not a universal refutation of every cipher.** It is a serious constraint on message-preserving ciphers whose state or syntactic dependence spans line wraps. A line-resetting cipher, line-local plaintext units, or a mechanism that restarts state at physical lines is not excluded by that result alone. Such variants need a complexity penalty and matched controls, not ad hoc exceptions.
7. **The paper's own Naibbe comparison is not our exact model.** It evaluates Greshko's six-table 5:2:2:2:1:1 weighting on Pliny, and reports one output sample. Our 52-card implementation, expanded workshop-cipher variants, and corrected IVTFF parser must be scored separately.
8. **Code availability is described but not yet independently located.** The article says deterministic scripts, manifests and a frozen reproduction ZIP are included in a repository and archive, with ZIP SHA-256 `97f22d3e89e8fffd73cea8f8d06db9ffccd1a18c54e88883985fb2435b0cb4f`. The paper text does not identify a public repository URL. GitHub code search for `run_open_reproduction.py` and repository search for Kummervold/Voynich did not surface the repository in this intake. Do not claim code execution until the author supplies or publishes the archive and its exact digest verifies.

## Required reproduction sequence

### Gate A — Source and corpus integrity
- Obtain the exact public reproduction ZIP and verify the stated SHA-256 before extraction.
- Run `publication/scripts/run_open_reproduction.py --check-data` and `--dry-run` unchanged.
- Verify the source transcriptions: STA1 RF1b v1.03, LSI_ivtff_0d.txt, GC2a-n.txt v101; pin exact bytes and licences.
- Verify the 79/22/125 partition manifests, timestamps, and runtime guards without opening the sealed 125 pages.
- Compare the paper's corpus counts and per-locus ledgers to our copies; document mismatches instead of normalizing them away.

### Gate B — Reproduce the text-only core
- Reproduce whole-stroke STA1 segmentation and the 11-class neighbour-JSD clustering.
- Reproduce the 24-link topology search and 241,920 symmetry-reduced placements.
- Reproduce frozen 27-page validation and aggregate 22-page blind metrics.
- Reproduce line-break boundary MI with the same within-page, boundary-type-preserving shuffle null; retain per-hand results and the 400/2,000 shuffle settings.
- Repeat on EVA and v101 only as declared cross-alphabet sensitivities, not substitutes for STA1.

### Gate C — Adversarial model competition
- Run the exact published Greshko Naibbe sample and our pinned 52-card Naibbe variant through the identical ten-metric battery.
- Add Averyanov's workshop-cipher model (local reuse, sandhi, spelling noise) as a distinct arm.
- Run Timm–Schinner's published generator at the exact seed and 29-line page structure.
- Include Kummervold's 11-class planar walk as a non-message generator.
- Add line-resetting Naibbe and line-resetting plaintext controls only as preregistered variants; report the extra state/reset complexity.
- Score the same frozen line, page and folio holdouts. No per-model tuning on validation or blind pages.

### Gate D — Independent image replication
- Acquire optical word-box XML and exact scan assets.
- Independently annotate a small, preregistered sample of margins and illustration-gap truncations with two blinded readers.
- Recompute exogenous headroom and right-wall space without using the target word's own bounding box.
- Test top-line plume, right-margin curl, left-margin Lag-1/Lag-2 and pre-drawn outline effects by folio/quire and hand.
- Apply multiple-testing correction and publish all negative/null strata.

## Immediate experiment we can run with current material

We can perform a limited EVA-level audit of the reported line-reset phenomenon using our existing ZL3b and IT2a transcriptions and the lossless IVTFF parser. This will measure raw last-glyph/first-glyph and token-edge dependence within lines versus across paragraph-internal line breaks, with within-page and boundary-type-preserving permutations.

This is **not** a reproduction of the paper's 11-class STA1 result, because EVA does not preserve all whole-stroke units. It is an independent sensitivity check that can expose gross contradictions or confirm that the line-reset pattern deserves priority before we obtain STA1 and the code bundle.

## Updated decision rule for our project

Do not abandon Naibbe on the basis of this paper alone. Do not continue treating Naibbe as the default explanation either. The next valid comparison is a common, frozen benchmark across (i) exact Greshko Naibbe, (ii) Averyanov workshop cipher, (iii) Timm–Schinner, (iv) Kummervold planar generator, and (v) language and shuffled controls. A model must pass planted-plaintext recovery before any failure to recover the Voynich is interpreted.

**Current conclusion:** the paper supplies a strong, testable alternative and a high-value falsification battery. Its headline results remain author-reported until we verify the archive, data, and code independently.
