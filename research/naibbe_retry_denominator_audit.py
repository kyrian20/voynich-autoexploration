#!/usr/bin/env python3
"""Exact five-rejected-bigram probability audit for pinned Naibbe v2."""
from __future__ import annotations
import argparse, csv, hashlib, json
from pathlib import Path

CLASSES = ("alpha", "beta1", "beta2", "beta3", "gamma1", "gamma2")
INITIAL = (28, 14, 11, 11, 7, 7)

def load_map(path: Path):
    raw = path.read_bytes()
    with path.open(newline="", encoding="utf-8-sig") as f:
        rows = list(csv.DictReader(f))
    mapping = {r["code"]: r["glyphs"] for r in rows}
    letters = tuple(sorted({r["code"].rsplit("_", 1)[-1] for r in rows}))
    return mapping, letters, hashlib.sha256(raw).hexdigest()

def calculate(mapping, letters, attempts=5):
    unigram = {v for k, v in mapping.items() if k.startswith("unigram_")}
    prefix = {(c, x): mapping[f"prefix_{c}_{x}"] for c in CLASSES for x in letters}
    suffix = {(c, x): mapping[f"suffix_{c}_{x}"] for c in CLASSES for x in letters}
    catalog = {}
    for c in CLASSES:
        for x in letters:
            for d in CLASSES:
                for y in letters:
                    glyph = prefix[c, x] + suffix[d, y]
                    catalog.setdefault(glyph, set()).add((c, x, d, y))
    probs = {}
    for x in letters:
        for y in letters:
            rejected = {
                (c, d) for c in CLASSES for d in CLASSES
                if (prefix[c, x] + suffix[d, y] in unigram
                    or len(catalog[prefix[c, x] + suffix[d, y]]) != 1)
            }
            states = {INITIAL: 1.0}
            for _ in range(attempts):
                nxt = {}
                for remaining, probability in states.items():
                    total = sum(remaining)
                    for i, ci in enumerate(CLASSES):
                        if not remaining[i]:
                            continue
                        for j, cj in enumerate(CLASSES):
                            available_j = remaining[j] - (1 if i == j else 0)
                            if available_j <= 0 or (ci, cj) not in rejected:
                                continue
                            p = probability * remaining[i] / total * available_j / (total - 1)
                            state = list(remaining)
                            state[i] -= 1
                            state[j] -= 1
                            key = tuple(state)
                            nxt[key] = nxt.get(key, 0.0) + p
                states = nxt
            probs[x + y] = sum(states.values())
    values = list(probs.values())
    return {
        "attempts": attempts,
        "alphabet": "".join(letters),
        "alphabet_size": len(letters),
        "pair_count": len(values),
        "mean_probability_valid_pairs": sum(values) / len(values),
        "mean_percent_valid_pairs": 100 * sum(values) / len(values),
        "mean_probability_if_wrong_26x26_denominator": sum(values) / 676,
        "top_pairs": sorted(probs.items(), key=lambda item: item[1], reverse=True)[:12],
        "nonzero_pairs": sum(v > 0 for v in values),
        "pair_probabilities": probs,
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mapping", default="research/vendor/naibbe-tables-5145f526.csv")
    parser.add_argument("--output", default="naibbe-retry-denominator-audit.json")
    args = parser.parse_args()
    mapping, letters, source_sha = load_map(Path(args.mapping))
    result = calculate(mapping, letters)
    result["mapping_sha256"] = source_sha
    result["mapping_rows"] = len(mapping)
    result["deck_composition"] = dict(zip(CLASSES, INITIAL))
    result["method"] = "Exact dynamic programming over ordered draws without replacement; two cards consumed per rejected bigram attempt; 78-card deck; five consecutive rejected attempts."
    Path(args.output).write_text(json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8")
    print(json.dumps({k:v for k,v in result.items() if k != "pair_probabilities"}, indent=2, sort_keys=True))

if __name__ == "__main__":
    main()
