#!/usr/bin/env python3
"""Exploratory EVA edge-coupling audit: within-line vs paragraph-internal line breaks.

This is not a reproduction of Kummervold's STA1/11-class analysis. It measures
last-EVA-character -> first-EVA-character mutual information using the
lossless IVTFF parser, with destination-character permutations within folio
and boundary type. Z is descriptive relative to the Monte Carlo null.
"""
from __future__ import annotations
from collections import Counter, defaultdict
import hashlib, json, random, re
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT))
from experiments.common_battery_2026_10_22.script import manuscript as _unused  # import contract check
from scripts.audit_token_policy_sensitivity import read_records
from scripts.ivtff_lossless import tokens

SOURCES = ("eva_zl3b.txt", "eva_it2a.txt")
REPLICATES = 2000
SEEDS = {"within": 17001, "cross_line": 17002}


def mutual_information(pairs):
    n = len(pairs)
    if not n:
        return 0.0
    left, right, joint = Counter(), Counter(), Counter()
    for x, y in pairs:
        left[x] += 1
        right[y] += 1
        joint[(x, y)] += 1
    def entropy(counts):
        total = sum(counts.values())
        return -sum((v / total) * __import__("math").log2(v / total) for v in counts.values())
    return entropy(left) + entropy(right) - entropy(joint)


def make_pairs(records, dialect):
    pages = defaultdict(list)
    for record in records:
        if dialect != "all" and record["currier"] != dialect:
            continue
        if not record["locus"].startswith("P"):
            continue
        match = re.search(r"\.(\d+)$", record["id"])
        if not match:
            raise ValueError(f"Malformed locus id: {record['id']}")
        payload = record["payload"]
        start = any(span.kind == "paragraph_start" for span in payload.spans)
        end = any(span.kind == "paragraph_end" for span in payload.spans)
        words = tokens([payload], uncertain_space="split")
        pages[record["folio"]].append({
            "line": int(match.group(1)), "words": words,
            "start": start, "end": end,
        })

    within, cross = [], []
    for folio, lines in pages.items():
        lines.sort(key=lambda row: row["line"])
        paragraph = 0
        previous = None
        for line in lines:
            if line["start"]:
                paragraph += 1
            line["paragraph"] = paragraph
            words = line["words"]
            within.extend((a[-1], b[0], folio) for a, b in zip(words, words[1:]) if a and b)
            if (previous is not None and previous["paragraph"] == paragraph
                    and previous["words"] and words):
                cross.append((previous["words"][-1][-1], words[0][0], folio))
            previous = line
            if line["end"]:
                paragraph += 1
    return pages, within, cross


def null_test(rows, seed):
    pairs = [(x, y) for x, y, _ in rows]
    observed = mutual_information(pairs)
    groups = defaultdict(list)
    for index, (_, _, folio) in enumerate(rows):
        groups[folio].append(index)
    rng = random.Random(seed)
    values = []
    destinations = [y for _, y, _ in rows]
    for _ in range(REPLICATES):
        shuffled = destinations.copy()
        for indices in groups.values():
            values_at_folio = [shuffled[i] for i in indices]
            rng.shuffle(values_at_folio)
            for i, value in zip(indices, values_at_folio):
                shuffled[i] = value
        values.append(mutual_information([(rows[i][0], shuffled[i]) for i in range(len(rows))]))
    mean = sum(values) / len(values)
    variance = sum((x - mean) ** 2 for x in values) / (len(values) - 1)
    sd = variance ** 0.5
    return {
        "n_pairs": len(rows), "observed_mi_bits": observed,
        "null_mean_mi_bits": mean, "null_sd_mi_bits": sd,
        "descriptive_z": (observed - mean) / sd if sd else None,
        "permutations": REPLICATES, "seed": seed,
    }


def run_source(filename):
    path = ROOT / "data" / "transcriptions" / filename
    raw, records = read_records(path)
    output = {
        "source": str(path.relative_to(ROOT)),
        "source_sha256": hashlib.sha256(raw).hexdigest(),
        "parser_sha256": hashlib.sha256((ROOT / "scripts/ivtff_lossless.py").read_bytes()).hexdigest(),
        "comma_policy": "split", "uncertain_glyph_policy": "primary",
        "ligature_policy": "expand", "drawing_space_policy": "split",
        "dialects": {},
    }
    for dialect in ("all", "A", "B"):
        pages, within, cross = make_pairs(records, dialect)
        output["dialects"][dialect] = {
            "folios": len(pages),
            "within_line": null_test(within, SEEDS["within"]),
            "paragraph_internal_line_break": null_test(cross, SEEDS["cross_line"]),
        }
    return output


def main():
    result = {
        "experiment": "exploratory_eva_edge_coupling_line_reset",
        "version": 1,
        "question": "Does last-EVA-character to first-EVA-character mutual information persist across paragraph-internal physical line breaks?",
        "not_a_replication_of": "Kummervold arXiv:2612.17262v2 STA1 whole-stroke 11-class boundary MI",
        "null": "Shuffle destination first characters within each folio and boundary type; preserve source characters and folio marginals.",
        "interpretation_limit": "Monte Carlo Z is descriptive, not a p-value; raw EVA characters are not STA1 whole-stroke classes.",
        "sources": [run_source(name) for name in SOURCES],
    }
    print(json.dumps(result, indent=2, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
