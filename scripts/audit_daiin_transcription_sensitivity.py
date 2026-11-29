#!/usr/bin/env python3
"""Folio-clustered sensitivity audit of exact 'daiin' line-initial preference across IVTFF witnesses."""
from __future__ import annotations

import argparse
import hashlib
import json
import random
import re
from pathlib import Path

FILES = {
    "ZL3b": ("eva_zl3b.txt", "bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc"),
    "ZL3a": ("zl3a.txt", "56419297682d338ff1a0a17f5ae251e3ee3e2c5bf05a62db04c5385ef30b36a2"),
    "IT2a": ("eva_it2a.txt", "7f27a8b0feed8f6de0a99900df6bf912dd1d295c38e5f830bac8b41c3f536fb5"),
}
HEADER = re.compile(r"^<(f(?:\d+[rv][1-6]?|Ros))>\s*(.*)$")
TEXT_LINE = re.compile(r"^<(f(?:\d+[rv][1-6]?|Ros))\.(\d+),[^>]*>\s*(.*)$")
TOKEN = re.compile(r"[a-z]+")
ALL_L = re.compile(r"\$L\s*=\s*([^\s>]+)")
LANG = re.compile(r"\$L\s*=\s*([AB])(?=\s|>|$)")
N_BOOT = 50_000
SEED = 20261129
ROOT = Path(__file__).resolve().parents[1]


def parse_view(path: Path, expected_sha: str) -> dict:
    raw = path.read_bytes()
    sha = hashlib.sha256(raw).hexdigest()
    if sha != expected_sha:
        raise ValueError(f"Source hash mismatch for {path.name}: {sha}")
    text = raw.decode("utf-8-sig")
    labels: dict[str, set[str]] = {}
    for row in text.splitlines():
        m = HEADER.match(row)
        if not m:
            continue
        folio, metadata = m.groups()
        values = set(ALL_L.findall(metadata))
        if len(values) > 1:
            raise ValueError(f"Conflicting $L values in {path.name} {folio}: {sorted(values)}")
        lang = LANG.search(metadata)
        if lang:
            labels.setdefault(folio, set()).add(lang.group(1))
    for folio, values in labels.items():
        if len(values) > 1:
            raise ValueError(f"Conflicting repeated folio $L in {path.name} {folio}: {sorted(values)}")
    folio_class = {f: next(iter(v)) for f, v in labels.items() if v}
    stats: dict[str, dict] = {}
    parsed_lines = 0
    for row in text.splitlines():
        m = TEXT_LINE.match(row)
        if not m:
            continue
        folio, _line_number, body = m.groups()
        body = re.sub(r"<[^>]*>|\{[^}]*\}|\[[^\]]*\]", " ", body).lower()
        tokens = TOKEN.findall(body)
        if not tokens:
            continue
        parsed_lines += 1
        n = tokens.count("daiin")
        if not n:
            continue
        f = stats.setdefault(folio, {
            "class": folio_class.get(folio, "unknown"),
            "bearing_lines": 0,
            "occurrences": 0,
            "observed_initial": 0,
            "expected_initial": 0.0,
        })
        f["bearing_lines"] += 1
        f["occurrences"] += n
        f["observed_initial"] += int(tokens[0] == "daiin")
        f["expected_initial"] += n / len(tokens)
    for f in stats.values():
        f["residual"] = f["observed_initial"] / f["bearing_lines"] - f["expected_initial"] / f["bearing_lines"]
    return {"sha256": sha, "bytes": len(raw), "parsed_lines": parsed_lines, "folios": stats}


def percentile(sorted_values: list[float], p: float) -> float:
    index = (len(sorted_values) - 1) * p
    low = int(index)
    high = min(low + 1, len(sorted_values) - 1)
    return sorted_values[low] + (sorted_values[high] - sorted_values[low]) * (index - low)


def bootstrap_mean(values: list[float], rng: random.Random) -> list[float]:
    n = len(values)
    if not n:
        return []
    return [sum(values[rng.randrange(n)] for _ in range(n)) / n for _ in range(N_BOOT)]


def summarize(view: dict, class_name: str, folio_ids: set[str] | None = None, seed: int = SEED) -> dict:
    selected = [
        (folio, row) for folio, row in view["folios"].items()
        if row["class"] == class_name and (folio_ids is None or folio in folio_ids)
    ]
    residuals = [row["residual"] for _, row in selected]
    n_lines = sum(row["bearing_lines"] for _, row in selected)
    observed = sum(row["observed_initial"] for _, row in selected)
    expected = sum(row["expected_initial"] for _, row in selected)
    rng = random.Random(seed)
    boot = bootstrap_mean(residuals, rng)
    boot.sort()
    return {
        "folios": len(selected),
        "target_bearing_lines": n_lines,
        "target_occurrences": sum(row["occurrences"] for _, row in selected),
        "observed_initial_lines": observed,
        "expected_initial_lines_under_within_line_exchangeability": expected,
        "line_weighted_residual": (observed - expected) / n_lines if n_lines else None,
        "equal_folio_mean_residual": sum(residuals) / len(residuals) if residuals else None,
        "positive_folios": sum(x > 0 for x in residuals),
        "zero_folios": sum(x == 0 for x in residuals),
        "negative_folios": sum(x < 0 for x in residuals),
        "bootstrap_replicates": N_BOOT,
        "bootstrap_seed": seed,
        "equal_folio_mean_residual_ci95": [percentile(boot, .025), percentile(boot, .975)] if boot else None,
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-dir", type=Path, default=ROOT / "data/transcriptions",
                        help="Directory containing the three frozen IVTFF transcription files (default: repo data/transcriptions).")
    args = parser.parse_args()
    views = {}
    for name, (filename, digest) in FILES.items():
        views[name] = parse_view(args.source_dir / filename, digest)
    common_b = set.intersection(*[
        {folio for folio, row in view["folios"].items() if row["class"] == "B"}
        for view in views.values()
    ])
    per_view = {}
    for index, (name, view) in enumerate(views.items()):
        per_view[name] = {
            "source_sha256": view["sha256"],
            "source_bytes": view["bytes"],
            "parsed_nonempty_text_lines": view["parsed_lines"],
            "all_A_target_bearing_folios": summarize(view, "A", seed=SEED + index),
            "all_B_target_bearing_folios": summarize(view, "B", seed=SEED + index),
            "all_unknown_target_bearing_folios": summarize(view, "unknown", seed=SEED + index),
            "common_B_folios": summarize(view, "B", common_b, seed=SEED + index),
        }
    paired_rng = random.Random(SEED + 100)
    common_residuals = {
        name: [views[name]["folios"][f]["residual"] for f in sorted(common_b)]
        for name in views
    }
    paired_means = {name: [] for name in views}
    paired_diffs = {"ZL3a_minus_ZL3b": [], "IT2a_minus_ZL3b": []}
    n = len(common_b)
    for _ in range(N_BOOT):
        indices = [paired_rng.randrange(n) for _ in range(n)]
        means = {
            name: sum(values[i] for i in indices) / n
            for name, values in common_residuals.items()
        }
        for name in views:
            paired_means[name].append(means[name])
        paired_diffs["ZL3a_minus_ZL3b"].append(means["ZL3a"] - means["ZL3b"])
        paired_diffs["IT2a_minus_ZL3b"].append(means["IT2a"] - means["ZL3b"])
    paired = {}
    for name, values in paired_means.items():
        values.sort()
        paired[name] = [percentile(values, .025), percentile(values, .975)]
    for name, values in paired_diffs.items():
        values.sort()
        paired[name] = {
            "paired_difference_ci95": [percentile(values, .025), percentile(values, .975)]
        }
    result = {
        "analysis": "Folio-clustered transcription sensitivity of the exact-daiin line-initial residual",
        "source_files": {name: {"path": FILES[name][0], **{k: v for k, v in view.items() if k != "folios"}}
                         for name, view in views.items()},
        "tokenization": "Same simple ASCII lowercase token policy as EXP-590: remove IVTFF tags, brace spans and square-bracket spans, then match [a-z]+; exact token daiin only.",
        "estimand": "For each physical folio with at least one daiin-bearing line, observed share of those lines starting with daiin minus the mean within-line exchangeability expectation count(daiin)/token_count; average residual equally across folios.",
        "null_control": "Within each line, token order is exchangeable; this gives an expected initial probability count(daiin)/token_count. The control deliberately ignores order and is not a linguistic model.",
        "bootstrap": {"unit": "folio", "replicates": N_BOOT, "seed": SEED, "ci": "two-sided percentile 95%; exploratory interval, not a confirmatory p-value"},
        "common_B_folios_across_all_transcriptions": len(common_b),
        "views": per_view,
        "paired_common_B_bootstrap": {
            "replicates": N_BOOT,
            "seed": SEED + 100,
            "mean_residual_ci95": paired,
        },
        "limitations": [
            "The target daiin and positional question were selected after earlier exploratory analyses; no adjustment can undo that selection.",
            "ZL3a, ZL3b and IT2a are alternative transcriptions of one manuscript, not independent witnesses or replications.",
            "The within-line exchangeability null preserves each line's token multiset but ignores syntax, line construction and folio-level dependence.",
            "The percentile bootstrap describes variation across observed folios; it does not establish a causal, grammatical or semantic role.",
            "ASCII tokenization omits or alters uncertain readings and extended EVA codes according to the declared EXP-590 policy.",
            "The source's internal reference-corpus KB is unavailable in this execution environment; this is a transcription-sensitivity diagnostic rather than a language-identification experiment.",
        ],
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
