#!/usr/bin/env python3
"""Exact audit of the stateful inverse's four-retry approximation.

Computes, for each plaintext letter pair, the probability that the first five
bigram attempts are all rejected by the pinned Naibbe v2 ambiguity predicate.
The 78-card deck is a uniformly shuffled multiset (28,14,11,11,7,7).
Only ten cards can be consumed in five attempts, so no deck recycle occurs.
"""
from __future__ import annotations
import csv, hashlib, json
from functools import lru_cache
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MAPPING = ROOT / "research/vendor/naibbe-tables-5145f526.csv"
EXPECTED_SHA256 = "4e7cfd54b7ec66515d39a51e11ec97e8e19b643b0b189124eebc3982e707dcec"
TABLES = ("alpha", "beta1", "beta2", "beta3", "gamma1", "gamma2")
INITIAL = (28, 14, 11, 11, 7, 7)
ALPHABET = "abcdefghijklmnopqrstuvwxyz"

def main():
    raw = MAPPING.read_bytes()
    actual_sha = hashlib.sha256(raw).hexdigest()
    if actual_sha != EXPECTED_SHA256:
        raise SystemExit(f"mapping SHA-256 mismatch: {actual_sha}")
    rows = csv.DictReader(raw.decode("utf-8-sig").splitlines())
    glyph_map = {row["code"]: row["glyphs"] for row in rows}
    unigram_glyphs = {glyph for code, glyph in glyph_map.items()
                      if code.startswith("unigram_")}

    def glyph(state, table, letter):
        code = f"{state}_{table}_{letter}"
        return glyph_map.get(code, code)  # matches pinned upstream fallback

    catalog = {}
    for first_table in TABLES:
        for first_letter in ALPHABET:
            for second_table in TABLES:
                for second_letter in ALPHABET:
                    combined = (glyph("prefix", first_table, first_letter) +
                                glyph("suffix", second_table, second_letter))
                    catalog.setdefault(combined, set()).add(
                        (first_table, first_letter, second_table, second_letter))

    def rejected_matrix(first_letter, second_letter):
        matrix = []
        for first_table in TABLES:
            row = []
            for second_table in TABLES:
                combined = (glyph("prefix", first_table, first_letter) +
                            glyph("suffix", second_table, second_letter))
                row.append(combined in unigram_glyphs or
                           len(catalog[combined]) != 1)
            matrix.append(row)
        return tuple(tuple(row) for row in matrix)

    def probability_five_rejections(first_letter, second_letter):
        bad = rejected_matrix(first_letter, second_letter)

        @lru_cache(maxsize=None)
        def recurse(state, attempts_left):
            if attempts_left == 0:
                return 1.0
            total = sum(state)
            if total < 2:
                state = INITIAL
                total = sum(state)
            probability = 0.0
            for i, count_i in enumerate(state):
                if not count_i:
                    continue
                after_first = list(state)
                after_first[i] -= 1
                remaining = total - 1
                p_first = count_i / total
                for j, count_j in enumerate(after_first):
                    if not count_j or not bad[i][j]:
                        continue
                    after_second = after_first.copy()
                    after_second[j] -= 1
                    p_second = count_j / remaining
                    probability += (p_first * p_second *
                                    recurse(tuple(after_second), attempts_left - 1))
            return probability

        return recurse(INITIAL, 5)

    results = []
    for first in ALPHABET:
        for second in ALPHABET:
            results.append({
                "pair": first + second,
                "probability_retry_cap_4_misses_path":
                    probability_five_rejections(first, second),
            })
    ranked = sorted(results,
                    key=lambda item: item["probability_retry_cap_4_misses_path"],
                    reverse=True)
    values = [item["probability_retry_cap_4_misses_path"] for item in results]
    output = {
        "method": "exact dynamic programming over ordered draws without replacement",
        "source_commit": "5145f526b52741a6dca14201147f687e62c7162e",
        "context_reference": "aaf31b50f549b7f987a9c20e24f420c4656b7432",
        "mapping_sha256": actual_sha,
        "deck_counts": dict(zip(TABLES, INITIAL)),
        "alphabet_size": len(ALPHABET),
        "letter_pairs": len(results),
        "retry_cap": 4,
        "event": "five consecutive rejected bigram attempts before an accepted attempt",
        "uniform_pair_mean_probability": sum(values) / len(values),
        "maximum_probability": ranked[0]["probability_retry_cap_4_misses_path"],
        "top_20": ranked[:20],
        "all_pairs": results,
        "limitations": [
            "Uniform weighting over all 676 letter pairs, not a Latin-corpus-weighted estimate.",
            "Exact for the first five attempts from a fresh shuffled 78-card deck; at most ten cards are drawn, so recycling is impossible in this event.",
            "Audits only the retry-cap truncation; it does not validate end-to-end decoding or the beam-search approximation.",
            "No Voynich folio or plaintext word spaces are involved."
        ]
    }
    out = ROOT / "naibbe-retry-cap-audit.json"
    out.write_text(json.dumps(output, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({k: v for k, v in output.items() if k != "all_pairs"}, indent=2))

if __name__ == "__main__":
    main()
