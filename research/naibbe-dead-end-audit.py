#!/usr/bin/env python3
"""Locate dead ends in the frozen Naibbe v2 inverse pilot without repairing EVA.

This diagnostic reuses the exact parser and inverse model from the frozen pilot.
It reports the furthest reachable character offset for each no-path line and
the unmatched suffix. It does not normalize, substitute, or reinterpret glyphs.
"""
import importlib.util
import json
import pathlib

ROOT = pathlib.Path(__file__).resolve().parents[2]
PILOT = ROOT / "research/naibbe-line-inverse-pilot.py"
spec = importlib.util.spec_from_file_location("frozen_pilot", PILOT)
pilot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pilot)


def reachable_offsets(cipher, inverse):
    reachable = {0}
    for pos in range(len(cipher)):
        if pos not in reachable:
            continue
        for end, _, _ in pilot.transitions(cipher, inverse, pos):
            reachable.add(end)
    return reachable


def longest_inventory_prefix(suffix, inverse):
    best = 0
    for token in inverse:
        n = min(len(token), len(suffix))
        i = 0
        while i < n and token[i] == suffix[i]:
            i += 1
        best = max(best, i)
    return best


def main():
    training = pilot.read_training()
    inverse, _ = pilot.build_models(training)
    lines = pilot.read_eva_p0()
    failures = []
    for row in lines:
        cipher = "".join(row["tokens"])
        offsets = reachable_offsets(cipher, inverse)
        if len(cipher) in offsets:
            continue
        frontier = max(offsets)
        suffix = cipher[frontier:]
        failures.append({
            "folio": row["folio"],
            "line": row["line"],
            "eva_tokens": len(row["tokens"]),
            "cipher_characters": len(cipher),
            "furthest_reachable_offset": frontier,
            "reachable_character_fraction": round(frontier / len(cipher), 6),
            "unmatched_suffix": suffix,
            "unmatched_suffix_length": len(suffix),
            "longest_prefix_of_any_inventory_token": longest_inventory_prefix(suffix, inverse),
            "interpretation": "diagnostic only; no repair or plaintext inference",
        })
    print(json.dumps({
        "task": "frozen Naibbe v2 inverse dead-end localization",
        "pilot_input_sha256": pilot.sha(pilot.EVA),
        "training_sha256": pilot.sha(pilot.TRAIN),
        "lines_examined": len(lines),
        "no_complete_path_lines": len(failures),
        "complete_path_lines": len(lines) - len(failures),
        "inverse_token_types": len(inverse),
        "failures": failures,
        "limitations": [
            "The same first 40 P0 lines and parser as the frozen pilot are reused.",
            "A furthest-reachable suffix is a localization, not a causal explanation.",
            "No EVA correction, ligature expansion, character substitution, or model tuning is performed.",
            "This is not a decipherment and does not test whether Naibbe generated the manuscript."
        ]
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
