#!/usr/bin/env python3
"""Audit Naibbe v2 inverse coverage using only ciphertext tokens the pinned
UNAMBIGUOUS=True encryptor can actually emit (singleton bigram pairs).
The frozen pilot is imported only for its pinned parser, data and transitions;
its legacy inverse is not reused because it admits rejected collisions.
"""
import contextlib
import hashlib
import importlib.util
import json
import math
import pathlib
from collections import defaultdict

ROOT = pathlib.Path(__file__).resolve().parents[1]
PILOT_PATH = ROOT / "research/naibbe-line-inverse-pilot.py"
spec = importlib.util.spec_from_file_location("frozen_pilot", PILOT_PATH)
pilot = importlib.util.module_from_spec(spec)
spec.loader.exec_module(pilot)
mod = pilot.mod


def build_emittable_inverse():
    weights = mod.CARD_WEIGHTS[True]
    denom = sum(weights.values())
    inverse = defaultdict(list)
    rejected_ambiguous = 0
    rejected_unigram_collision = 0

    def add(token, plain, probability):
        if token and probability > 0:
            inverse[token].append((plain, math.log(probability)))

    # Unigrams: the same glyph may occur in multiple decks, but maps to the
    # same plaintext letter; retain its probability alternatives.
    for letter in mod.ALPHABET:
        for deck in mod.TABLES:
            glyph = mod.placeholder_to_glyph.get(f"unigram_{deck}_{letter}")
            if glyph:
                add(glyph, letter, weights[deck] / denom)

    # The upstream encryptor rejects every bigram token with more than one
    # possible (prefix, suffix) pair, and every token colliding with a unigram.
    for token, pairs in mod.bigram_catalog.items():
        if token in mod.unigram_glyphs:
            rejected_unigram_collision += 1
            continue
        if len(pairs) != 1:
            rejected_ambiguous += 1
            continue
        primary, secondary = next(iter(pairs))
        a = primary.rsplit("_", 1)[1]
        b = secondary.rsplit("_", 1)[1]
        d1, d2 = primary.split("_")[1], secondary.split("_")[1]
        probability = (weights[d1] / denom) * (
            (weights[d2] - (1 if d1 == d2 else 0)) / (denom - 1)
        )
        add(token, a + b, probability)

    inverse = {token: sorted(set(options)) for token, options in inverse.items()}
    return inverse, rejected_ambiguous, rejected_unigram_collision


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
    inverse, rejected_ambiguous, rejected_unigram_collision = build_emittable_inverse()
    legacy_inverse, _ = pilot.build_models(pilot.read_training())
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
            "longest_prefix_of_emittable_inventory_token": longest_inventory_prefix(suffix, inverse),
        })

    BLIND_PILOT_PATH = ROOT / "research/naibbe-blind-inverse-pilot.py"
    blind_source = BLIND_PILOT_PATH.read_text(encoding="utf-8")
    blind_findings = {
        "blind_pilot_sha256": hashlib.sha256(BLIND_PILOT_PATH.read_bytes()).hexdigest(),
        "uses_cipher_split": "cipher.split()" in blind_source,
        "uses_respace_line": "mod.respace_line(" in blind_source,
        "reports_only_3pct_space_deletion": "3% deletion only" in blind_source,
        "tracks_deck_permutation_state": any(x in blind_source for x in ("deck_state", "draw_index", "reshuffle_state")),
        "interpretation": "If cipher.split() is used after respace_line, surviving ciphertext separators are exposed to the decoder; this is not a fully separator-blind line inverse. Absence of deck-state tracking means this pilot is not a stateful inverse of the 78-card process."
    }
    result = {
        "task": "Naibbe v2 inverse audit with encryptor-emittable token inventory",
        "pilot_script_sha256": hashlib.sha256(PILOT_PATH.read_bytes()).hexdigest(),
        "eva_sha256": pilot.sha(pilot.EVA),
        "training_sha256": pilot.sha(pilot.TRAIN),
        "lines_examined": len(lines),
        "complete_path_lines": len(lines) - len(failures),
        "no_complete_path_lines": len(failures),
        "legacy_inverse_token_types_including_rejected_collisions": len(legacy_inverse),
        "emittable_inverse_token_types": len(inverse),
        "ambiguous_bigram_token_types_excluded": rejected_ambiguous,
        "bigram_tokens_colliding_with_unigrams_excluded": rejected_unigram_collision,
        "failure_details": failures,\n        "blind_inverse_code_audit": blind_findings,
        "method": [
            "Uses the pinned Naibbe v2 tables and the exact P0 EVA parser from the frozen pilot.",
            "Includes a bigram token only if the upstream UNAMBIGUOUS=True encryptor can accept its unique pair.",
            "Excludes every bigram token with multiple possible prefix/suffix pairs and every unigram collision.",
            "Does not normalize, repair, substitute, or reinterpret EVA characters.",
            "Does not claim that Naibbe generated the Voynich manuscript."
        ]
    }
    print(json.dumps(result, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
