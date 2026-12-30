#!/usr/bin/env python3
"""Folio-cluster sensitivity for the three exact variants already named in EXP-593.

Retrospective, exploratory family-wise interval; not a confirmatory or decipherment test.
"""
from __future__ import annotations
import argparse, hashlib, json, math, re
from pathlib import Path
from typing import Any

EXPECTED_SOURCE_SHA256 = "bf5b6d4ac1e3a51b1847a9c388318d609020441ccd56984c901c32b09beccafc"
CANDIDATES = ("daiin", "dain", "daiiin")
BOOTSTRAP_REPLICATES = 20_000
BOOTSTRAP_SEED = 20261230

def parse_ivtff(text: str):
    page_classes: dict[str, str] = {}
    records: list[dict[str, Any]] = []
    empty_records = 0
    for raw in text.splitlines():
        header = re.match(r"^<([A-Za-z][A-Za-z0-9]*)>\s*(.*)$", raw)
        if header:
            label = re.search(r"\$L=([AB])", header.group(2))
            page_classes[header.group(1)] = label.group(1) if label else "unknown"
            continue
        line = re.match(r"^<([A-Za-z][A-Za-z0-9]*)\.(\d+),([^>]+)>\s*(.*)$", raw)
        if not line:
            continue
        page, line_number, flags, body = line.groups()
        body = re.sub(r"<[^>]*>", " ", body)
        body = re.sub(r"\{[^}]*\}", " ", body)
        body = re.sub(r"\[[^\]]*\]", " ", body)
        tokens = re.findall(r"[a-z]+", body.lower())
        if not tokens:
            empty_records += 1
            continue
        records.append({"page": page, "line": int(line_number), "flags": flags,
                        "class": page_classes.get(page, "unknown"), "tokens": tokens})
    return page_classes, records, empty_records

def summarize_token(records: list[dict[str, Any]], token: str):
    by_page: dict[str, dict[str, Any]] = {}
    total_occurrences = line_occurrences = 0
    for record in records:
        tokens = record["tokens"]
        count = tokens.count(token)
        if not count:
            continue
        page = record["page"]
        if page not in by_page:
            by_page[page] = {"class": record["class"], "lines": 0, "starts": 0,
                             "ends": 0, "occurrences": 0}
        cell = by_page[page]
        cell["lines"] += 1
        cell["starts"] += int(tokens[0] == token)
        cell["ends"] += int(tokens[-1] == token)
        cell["occurrences"] += count
        total_occurrences += count
        line_occurrences += 1

    per_class = {}
    for cls in ("A", "B", "unknown"):
        cells = [x for x in by_page.values() if x["class"] == cls]
        lines = sum(x["lines"] for x in cells)
        starts = sum(x["starts"] for x in cells)
        ends = sum(x["ends"] for x in cells)
        per_class[cls] = {
            "pages_with_token": len(cells), "lines_containing_token": lines,
            "token_occurrences": sum(x["occurrences"] for x in cells),
            "starting_lines": starts, "ending_lines": ends,
            "initial_share": starts / lines if lines else None,
            "final_share": ends / lines if lines else None,
            "folio_rates": [x["starts"] / x["lines"] for x in cells],
        }
    a, b = per_class["A"]["folio_rates"], per_class["B"]["folio_rates"]
    a_mean = sum(a) / len(a) if a else None
    b_mean = sum(b) / len(b) if b else None
    return {
        "token": token, "pages_with_token": len(by_page),
        "lines_containing_token": line_occurrences,
        "token_occurrences": total_occurrences,
        **{cls: {k: v for k, v in data.items() if k != "folio_rates"}
           for cls, data in per_class.items()},
        "difference_A_minus_B": a_mean - b_mean if a_mean is not None and b_mean is not None else None,
        "_bootstrap_groups": {"A": a, "B": b},
    }

class XorShift32:
    def __init__(self, seed: int):
        self.state = seed & 0xFFFFFFFF
    def random(self) -> float:
        x = self.state
        x ^= (x << 13) & 0xFFFFFFFF
        x ^= x >> 17
        x ^= (x << 5) & 0xFFFFFFFF
        self.state = x & 0xFFFFFFFF
        return self.state / 4294967296.0

def bootstrap_family(summaries):
    rng = XorShift32(BOOTSTRAP_SEED)
    deviations = {name: [] for name in CANDIDATES}
    points = {name: summaries[name]["difference_A_minus_B"] for name in CANDIDATES}
    for _ in range(BOOTSTRAP_REPLICATES):
        for name in CANDIDATES:
            groups = summaries[name]["_bootstrap_groups"]
            a, b = groups["A"], groups["B"]
            if not a or not b:
                raise ValueError(f"Missing Currier A/B folio support for {name}")
            def sampled_mean(values):
                total = 0.0
                for _ in range(len(values)):
                    total += values[int(rng.random() * len(values))]
                return total / len(values)
            deviations[name].append(sampled_mean(a) - sampled_mean(b) - points[name])
    sds = {}
    for name in CANDIDATES:
        values = deviations[name]
        center = sum(values) / len(values)
        sds[name] = math.sqrt(sum((x-center)**2 for x in values) / len(values))
    max_z = []
    for i in range(BOOTSTRAP_REPLICATES):
        max_z.append(max(abs(deviations[name][i] / sds[name]) if sds[name] else 0.0
                         for name in CANDIDATES))
    max_z.sort()
    critical = max_z[int(0.95 * BOOTSTRAP_REPLICATES)]
    return {
        "method": "stratified page/folio-cluster bootstrap within Currier A and B; simultaneous max-|z| interval over the three pre-existing EXP-593 exact variants",
        "replicates": BOOTSTRAP_REPLICATES, "seed": BOOTSTRAP_SEED,
        "max_t_critical_95": critical,
        "simultaneous_95_intervals": {
            name: {"difference_A_minus_B": points[name], "bootstrap_sd": sds[name],
                   "lower": points[name] - critical*sds[name],
                   "upper": points[name] + critical*sds[name]}
            for name in CANDIDATES
        },
    }

def analyze(text: str, source_sha256: str):
    page_classes, records, empty_records = parse_ivtff(text)
    token_total = sum(len(x["tokens"]) for x in records)
    summaries = {name: summarize_token(records, name) for name in CANDIDATES}
    bootstrap = bootstrap_family(summaries)
    daiin = summaries["daiin"]
    assert len(records) == 5376, f"Unexpected parsed line count: {len(records)}"
    assert token_total == 39594, f"Unexpected token count: {token_total}"
    assert empty_records == 9, f"Unexpected empty record count: {empty_records}"
    assert daiin["token_occurrences"] == 853
    assert daiin["lines_containing_token"] == 740
    assert daiin["A"]["starting_lines"] == 60
    assert daiin["B"]["starting_lines"] == 91
    assert daiin["unknown"]["starting_lines"] == 10
    for summary in summaries.values():
        summary.pop("_bootstrap_groups")
    return {
        "status": "EXPLORATORY_FAMILYWISE_SENSITIVITY_NOT_CONFIRMATORY",
        "source": "data/transcriptions/eva_zl3b.txt", "source_sha256": source_sha256,
        "expected_source_sha256": EXPECTED_SOURCE_SHA256,
        "source_hash_matches": source_sha256 == EXPECTED_SOURCE_SHA256,
        "page_count": len(page_classes), "parsed_nonempty_line_records": len(records),
        "empty_line_records": empty_records, "token_count": token_total,
        "candidate_family": list(CANDIDATES), "candidates": summaries,
        "bootstrap": bootstrap,
        "limitations": [
            "Family correction covers only the three exact variants already named in EXP-593, not all possible Voynich tokens.",
            "The candidate family and analysis are retrospective, not preregistered confirmatory tests.",
            "Units are page-side clusters from IVTFF; they are not a codicological physical-leaf holdout.",
            "ZL3b is one transcription of one manuscript; ZL3a and IT2a are not independent manuscripts.",
            "The interval is descriptive and does not establish language, plaintext, or translation.",
            "Tokenization removes IVTFF angle-bracket tags, brace spans and square-bracket spans before counting lowercase ASCII runs.",
        ],
    }

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--out", required=True)
    args = parser.parse_args()
    source = Path(args.input).read_bytes()
    source_sha = hashlib.sha256(source).hexdigest()
    if source_sha != EXPECTED_SOURCE_SHA256:
        raise SystemExit(f"Source SHA-256 mismatch: {source_sha}")
    result = analyze(source.decode("utf-8"), source_sha)
    output = Path(args.out)
    output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    rows = []
    for name in CANDIDATES:
        ci = result["bootstrap"]["simultaneous_95_intervals"][name]
        rows.append(f"| {name} | {ci['difference_A_minus_B']:.6f} | [{ci['lower']:.6f}, {ci['upper']:.6f}] |")
    md = [
        "# Folio-cluster family sensitivity for EXP-593 variants", "",
        f"- Source SHA-256: {source_sha}",
        f"- Parsed nonempty line records: {result['parsed_nonempty_line_records']}",
        f"- Token count: {result['token_count']}",
        f"- Bootstrap: {BOOTSTRAP_REPLICATES:,} replicates; seed {BOOTSTRAP_SEED}",
        f"- Simultaneous max-|z| critical value: {result['bootstrap']['max_t_critical_95']:.6f}", "",
        "| Exact token | Mean folio rate difference A − B | Simultaneous 95% interval |",
        "|---|---:|---:|", *rows, "",
        "Page rate = share of lines containing the exact token that start with it. Pages are resampled within Currier A/B.",
        "Intervals are simultaneous only across the three exact variants already present in EXP-593.", "",
        "This is retrospective exploratory sensitivity analysis, not a preregistered test, physical-leaf holdout, or decipherment.", "",
        "## Limitations", *[f"- {x}" for x in result["limitations"]], "",
    ]
    output.with_suffix(".md").write_text("\n".join(md), encoding="utf-8")
    digest = hashlib.sha256(output.read_bytes()).hexdigest()
    output.with_suffix(output.suffix + ".sha256").write_text(f"{digest}  {output.name}\n", encoding="ascii")
    print(json.dumps({"status": result["status"], "source_sha256": source_sha,
                      "output_sha256": digest, "bootstrap": result["bootstrap"]}, indent=2))

if __name__ == "__main__":
    main()
