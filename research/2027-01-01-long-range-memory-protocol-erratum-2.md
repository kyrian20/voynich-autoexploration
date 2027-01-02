# Protocol erratum 2: resolve the Naibbe line-reset call boundary

Date: 2027-01-01
Status: source-level correction; supersedes the Naibbe lifecycle paragraph in erratum 1.
Pinned source: greshko/naibbe-cipher@5145f526b52741a6dca14201147f687e62c7162e
Context: aaf31b50f549b7f987a9c20e24f420c4656b7432

## Correction

Erratum 1 incorrectly inferred that the pinned command-line encoder carries one deck across a whole source unit. That statement confuses the lifecycle inside `encrypt_naibbe` with the call site in `__main__`.

In the pinned `naibbe_v2.py`:

1. `encrypt_naibbe(...)` creates a fresh shuffled deck at the start of each function call and recycles it only when that call's deck is exhausted.
2. The command-line driver iterates over the input file line by line and invokes `encrypt_naibbe(cleaned, ...)` separately for each nonempty cleaned line.
3. Therefore, under the pinned command-line workflow, the deck resets at every nonempty input line. Blank/empty cleaned lines produce blank output and do not invoke the cipher.
4. `respace_plaintext` is also called separately for each line. It removes spaces from that line, then applies RESPACING=17 (unigram probability 17/36; bigram probability 19/36), forcing a final singleton when needed.
5. The per-line ciphertext output is joined with spaces between emitted glyph tokens. Optional output respacing is a later formatting operation and does not change the deck lifecycle.

Thus, the faithful control for the published line-oriented workflow is one `encrypt_naibbe` call per nonempty source line, with a fresh deck per line and recycling only within that line. A continuous whole-document call is a distinct ablation and must not be labelled as the pinned CLI workflow.

## Required changes to the long-range protocol

- Replace erratum 1's claim that deck state persists across a whole source unit with the per-nonempty-line lifecycle above.
- Generate each source line independently through the pinned CLI call boundary; record the exact line input, cleaned line, respaced plaintext, seed/RNG state, deck sequence, ambiguity retries, and ciphertext.
- Preserve physical-leaf and line boundaries in the resulting dataset. Long-range statistics may cross line boundaries only when evaluating a manuscript-generative sequence; the Naibbe control must preserve its independent per-line encoding process and then be reassembled in the original line order.
- Include a separately labelled continuous-call Naibbe ablation to quantify the effect of removing line resets. Never substitute it for the pinned line-oriented control.
- Do not score original plaintext spaces as recoverable. Keep letter accuracy, emitted glyph-token boundaries, inferred plaintext segmentation, and original spaces as separate outcomes.

## Verification basis

The correction follows the exact call structure in the pinned source:
- `encrypt_naibbe` creates `deck = create_card_deck(use_78)` and `deck_index = 0` inside the function.
- The `__main__` file loop calls `encrypt_naibbe(cleaned, ...)` inside `for line in fin`.
- Empty cleaned lines bypass the function and write blank output.

This is a source-code lifecycle verification, not a new ciphertext experiment. No EXP scripts, numbering, frozen inputs, or holdout data are changed. The previous erratum remains in history but its contrary lifecycle statement is superseded here.
