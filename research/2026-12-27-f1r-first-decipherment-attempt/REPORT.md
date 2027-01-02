# First constrained decipherment attempt: folio f1r

Date: 2026-12-27  
Status: exploratory candidate analysis; **not a decipherment**.

## Purpose

Move from corpus-level description to a concrete, falsifiable reading attempt without assigning meanings by intuition. This first pass uses f1r because its ZL3b transcription is directly available and its four paragraph blocks provide repeated internal context. It is not assumed to be representative of the manuscript.

## Frozen source and scope

- Primary transcription: `data/transcriptions/eva_zl3b.txt`, ZL3b EVA 3b (13 May 2025), full IVTFF corpus.
- Repository blob SHA reported by GitHub at inspection: `2a4533ab9bdfa85db9bad602d590978953055df1`.
- Folio metadata: `f1r`, Currier A, hand 1.
- Scope: four paragraph blocks, lines 1–28. Marginal annotations and non-Voynich signature are excluded.
- EVA spellings and punctuation are retained as transcription, not treated as phonetic values.

## Observed f1r sequences

The opening paragraph begins:

```text
fachys.ykal.ar.ataiin.shol.shory.[cth:oto]res.y.kor.sholdy
sory.ckhar.or,y.kair.chtaiin.shar.ase.cthar.cthar,dan
syaiir.sheky.or.ykaiin.shod.cthoary.cthes.daraiin.sy
soiin.oteey.oteo[s:r],roloty.cthiar,daiin.okaiin.or.okan
sair,y.chear.cthaiin.cphar.cfhaiin
ydaraishy
```

Other repeated forms in the same folio include `daiin`, `dain`, `shol`, `shody`, `chol`, `chor`, `cthy`, and `okaiin`. These are transliteration strings; no sound or meaning is assumed.

## Candidate hypothesis H-F1R-01

**Hypothesis:** at least some recurring EVA word forms in f1r behave as stable lexical or morphemic units across paragraph contexts, while their distribution is constrained by position and local context. In particular, `daiin` and `dain` must not be assigned the same meaning merely because they look similar; their contexts and line positions must be compared separately.

This is deliberately weaker than proposing a language or translation. It is the necessary first gate: determine whether a candidate mapping can predict unseen occurrences rather than merely fit the opening line.

### Predictions

1. A proposed value for any recurring form must remain stable across all its occurrences in f1r and then in held-out folios of the same Currier class.
2. If `daiin` and `dain` are claimed to be related forms, the relation must predict their distribution and neighboring forms outside f1r.
3. Any proposed segmentation or boundary rule must improve held-out prediction over the literal EVA-token baseline and over shuffled/control sequences.
4. A semantic gloss must be supported by independent contextual evidence (for example, a securely identified label or an independently justified illustration relation); the plant/illustration context alone is not a word-level translation key.

## What existing evidence does and does not permit

- Prior positional work reports that `daiin` has different positional profiles across Currier A/B, but earlier experiments and parser limitations mean these observations are leads, not semantic translations.
- EXP-050 reported line-final enrichment for `daiin` in Currier A, while its own broader interpretation that a d-initial “stem” acts as a line-final marker is not established by the reported descriptive statistics. This attempt does **not** inherit that semantic claim.
- The current project strategy requires calibration on known plaintext/cipher controls before applying a reversible cipher model to Voynich text.
- The Naibbe line-reset inverse correction and model-competition protocol remain separate infrastructure/method work; no Naibbe plaintext is claimed here.

## Immediate tests required before a gloss

1. Reconstruct the complete f1r token inventory from the frozen source with a lossless parser; preserve uncertain readings and IVTFF locus metadata.
2. Produce a concordance for every f1r token, including paragraph, line, token index, Currier class, and all occurrences elsewhere.
3. Compare f1r occurrences with same-token contexts in Currier A holdout folios, then test on Currier B separately.
4. Evaluate candidate morphology using held-out prediction and controls selected without inspecting their target positional profiles.
5. Only after a candidate passes these gates, attempt a minimal gloss and test it on a second, unopened passage.

## Current result

No word has been translated. No sentence-level reading is proposed. The concrete progress in this note is a frozen passage, a narrowly stated hypothesis, explicit predictions, and rejection criteria. A visually plausible or intuitively attractive translation that fails these tests must be discarded.

## References

- Zandbergen & Landini / EVMT, ZL3b EVA 3b transcription, 13 May 2025, via the repository's transcription manifest.
- Repository strategy: `research/DECIPHERMENT_AND_RECOGNITION_STRATEGY_2026-10-25.md`.
- Existing positional analysis: `experiments/exp_050_daiin_positional/result.md`.
- Naibbe model competition preregistration: PR #333 (protocol only; not an experiment or decipherment).
