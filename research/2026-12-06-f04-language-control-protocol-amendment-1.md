# F04 language-control protocol amendment 1 — 2026-12-06

**Status: frozen before any control statistic was computed.** The first execution stopped at the capacity check: the verified Caesar body contains 20,524 tokens under the frozen Unicode-letter tokenizer, while all ZL3b P0 rows require 32,844 valid word slots. It produced no language-control statistic. The Italian body is longer, but using unequal Voynich masks would invalidate the planned comparison.

## Amendment

Use a common 20,000-valid-slot subset of ZL3b P0 lines, permitting the same mask for both language controls. Select complete P0 rows by ascending SHA-256 of `page_id + "." + locus` and greedily accept each row if its valid-slot count keeps the total at or below 20,000; skip rows that would exceed the target and continue through all rows. Then restore original transcription order. This rule uses only line identifiers and valid-slot counts, not word lengths, the target statistic, Currier class, or control outcomes. It samples across the manuscript rather than taking an early contiguous passage. If the algorithm leaves more than 200 valid slots unused, stop and report the capacity problem without changing the rule.

Recompute the Voynich contrast on this exact subset, then assign control words in source order to its valid slots. Preserve all selected rows' slot masks. Use the same frozen metric, controls, extraction, seeds and 1,999 line-composition permutations from the base protocol. Record selected line IDs and the resulting pair counts so the sample can be rebuilt. Interpretation remains descriptive; this subset does not constitute a held-out test.
