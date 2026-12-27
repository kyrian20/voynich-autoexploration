#!/usr/bin/env python3
"""Exploratory F04 continuity audit; no EXP ID or decipherment claim.

IVTFF/EVA full stops are ordinary word separators, not barriers. Commas,
drawing-space markers, comments, alternatives, ligatures and other non-glyph
annotations are conservative hard barriers. The lexer preserves this distinction.
"""
import json
import math
import random
import re
import sys
from collections import defaultdict
from pathlib import Path

# When executed as a script, Python starts with scripts/ on sys.path.
# Add the repository root explicitly so the namespace-package import is stable in CI.
ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

from scripts.ivtff_lossless import lex

SRC = "data/transcriptions/eva_zl3b.txt"
SEED = 20261227
N_PERM = 5000
LOCUS = re.compile(r"^<(f\d+[rv]\d*)\.(\d+),[^>]*P0>\s*(.*)$")


def pearson(pairs):
    n = len(pairs)
    if n < 3:
        return None
    xs = [x for x, y in pairs]
    ys = [y for x, y in pairs]
    mx = sum(xs) / n
    my = sum(ys) / n
    vx = sum((x - mx) ** 2 for x in xs)
    vy = sum((y - my) ** 2 for y in ys)
    if vx == 0 or vy == 0:
        return None
    return sum((x - mx) * (y - my) for x, y in pairs) / math.sqrt(vx * vy)


def tokenize_segments(body):
    """Return token-length sequences; '.' splits words but not segments."""
    payload = lex(body)
    if payload.diagnostics:
        raise ValueError(f"Unresolved IVTFF payload: {payload.diagnostics}")

    segments = []
    segment = []
    word = []

    def flush_word():
        if word:
            segment.append(len(word))
            word.clear()

    def flush_segment():
        flush_word()
        if segment:
            segments.append(segment.copy())
            segment.clear()

    for span in payload.spans:
        if span.kind == "glyph":
            if re.fullmatch(r"[a-z]", span.raw):
                word.append(span.raw)
            else:
                flush_word()
                flush_segment()
        elif span.kind == "word_space":
            # A full stop is the normal IVTFF word separator.
            flush_word()
        elif span.kind == "layout_whitespace":
            continue
        else:
            # Commas/uncertain spaces and all explicit annotations are barriers.
            flush_segment()

    flush_segment()
    return segments


def main():
    pages = defaultdict(list)
    with open(SRC, encoding="utf-8") as handle:
        for raw in handle:
            match = LOCUS.match(raw.strip())
            if not match:
                continue
            page, line, body = match.group(1), int(match.group(2)), match.group(3)
            segments = tokenize_segments(body)
            if segments:
                pages[page].append({"line": line, "segments": segments})

    within = []
    vertical = []
    for rows in pages.values():
        rows.sort(key=lambda row: row["line"])
        for row in rows:
            for segment in row["segments"]:
                within.extend(zip(segment[:-1], segment[1:]))
        for first, second in zip(rows[:-1], rows[1:]):
            if second["line"] == first["line"] + 1:
                vertical.append((
                    first["segments"][-1][-1],
                    second["segments"][0][0],
                ))

    observed = {
        "within_line": pearson(within),
        "vertical_consecutive_loci": pearson(vertical),
    }
    rng = random.Random(SEED)
    null_within = []
    null_vertical = []
    source_segments = [
        segment
        for rows in pages.values()
        for row in rows
        for segment in row["segments"]
        if len(segment) >= 2
    ]

    for _ in range(N_PERM):
        within_null = []
        for sequence in source_segments:
            shuffled = sequence[:]
            rng.shuffle(shuffled)
            within_null.extend(zip(shuffled[:-1], shuffled[1:]))
        null_within.append(pearson(within_null))

        vertical_null = []
        for rows in pages.values():
            rows = sorted(rows, key=lambda row: row["line"])
            adjacent = [
                (a, b) for a, b in zip(rows[:-1], rows[1:])
                if b["line"] == a["line"] + 1
            ]
            starts = [b["segments"][0][0] for a, b in adjacent]
            rng.shuffle(starts)
            vertical_null.extend(
                (a["segments"][-1][-1], start)
                for (a, _), start in zip(adjacent, starts)
            )
        null_vertical.append(pearson(vertical_null))

    def summarize(observed_value, values):
        valid = [value for value in values if value is not None]
        if observed_value is None or not valid:
            return {"observed": observed_value, "null_n": len(valid)}
        return {
            "observed": observed_value,
            "null_n": len(valid),
            "null_mean": sum(valid) / len(valid),
            "empirical_two_sided_p": (
                1 + sum(abs(value) >= abs(observed_value) for value in valid)
            ) / (1 + len(valid)),
        }

    result = {
        "source": SRC,
        "seed": SEED,
        "permutations": N_PERM,
        "folios": len(pages),
        "within_pairs": len(within),
        "vertical_pairs": len(vertical),
        "within_line": summarize(observed["within_line"], null_within),
        "vertical_consecutive_loci": summarize(
            observed["vertical_consecutive_loci"], null_vertical
        ),
        "parser": (
            "IVTFF lossless lexer; full stop is word separator; uncertain comma, "
            "drawing spaces, comments, alternatives and non-glyph annotations "
            "are hard barriers"
        ),
        "limitations": [
            "exploratory, not a registered EXP",
            "simple Pearson length covariance only",
            "permutations are line/folio constrained but not a full matched positional null",
            "P0 loci only; transcript annotations and tokenization remain consequential",
            "no inference about language, meaning, or decipherment",
        ],
    }
    rendered = json.dumps(result, indent=2, sort_keys=True)
    print(rendered)
    with open("research/experiments/f04_barrier_continuity_audit.json", "w") as handle:
        handle.write(rendered + "\n")
    with open("research/experiments/f04_barrier_continuity_audit.md", "w") as handle:
        handle.write(
            "# F04 barrier and continuity audit\n\n"
            "Exploratory audit only; no EXP ID and no decipherment claim.\n\n"
            "```json\n" + rendered + "\n```\n"
        )


if __name__ == "__main__":
    main()
