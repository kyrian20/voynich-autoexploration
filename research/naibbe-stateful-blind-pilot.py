#!/usr/bin/env python3
"""Stateful Naibbe blind pilot: train Caesar, test held-out Virgil.

Compares the same finite-deck Viterbi inverse with and without a Caesar-trained
character trigram scorer. This is a bounded implementation pilot, not an EXP.
"""
import hashlib
import importlib.util
import json
import math
import os
import pathlib
import random
import sys
from collections import Counter

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "research"))
from naibbe_stateful_inverse import decode_stream, load_glyph_map

UPSTREAM = ROOT / "research/vendor/naibbe-v2-5145f526.py"
TABLE = ROOT / "research/vendor/naibbe-tables-5145f526.csv"
TRAIN = ROOT / "data/reference_corpora/latin/caesar_de_bello_gallico_latin.txt"
TEST = ROOT / "data/reference_corpora/latin/virgil_aeneid_latin.txt"
SEEDS = (19, 2706, 20261228)
TEST_LIMIT = 10
RETRY_CAP = 2
BEAM_WIDTH = 32


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def load_upstream():
    os.chdir(ROOT)
    spec = importlib.util.spec_from_file_location("naibbe_pinned", UPSTREAM)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def eligible_rows(path, module):
    output = []
    for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
        cleaned = module.clean_line(line)
        if 35 <= len(cleaned) <= 220 and len(set(cleaned)) > 8 and set(cleaned) <= set(module.ALPHABET):
            output.append(cleaned)
    return output


def make_language_model(lines, alphabet):
    trigram = Counter()
    bigram = Counter()
    model_alphabet = set(alphabet) | {"$"}
    for line in lines:
        marked = "^^" + line + "$"
        for index in range(2, len(marked)):
            trigram[marked[index - 2:index + 1]] += 1
            bigram[marked[index - 2:index]] += 1

    def log_probability(context, next_letter):
        context = context[-2:]
        return math.log(
            (trigram[context + next_letter] + 0.25)
            / (bigram[context] + 0.25 * len(model_alphabet))
        )
    return log_probability


def edit_distance(left, right):
    previous = list(range(len(right) + 1))
    for i, a in enumerate(left, 1):
        current = [i]
        for j, b in enumerate(right, 1):
            current.append(min(
                previous[j] + 1,
                current[j - 1] + 1,
                previous[j - 1] + (a != b),
            ))
        previous = current
    return previous[-1]


def boundary_positions(tokens):
    positions = set()
    offset = 0
    for token in tokens[:-1]:
        offset += len(token)
        positions.add(offset)
    return positions


def boundary_counts(predicted, truth):
    p = boundary_positions(predicted)
    t = boundary_positions(truth)
    true_positive = len(p & t)
    return true_positive, len(p), len(t)


def main():
    upstream = load_upstream()
    training = eligible_rows(TRAIN, upstream)[:500]
    testing = eligible_rows(TEST, upstream)[:TEST_LIMIT]
    if len(training) < 100 or len(testing) < TEST_LIMIT:
        raise SystemExit(f"Insufficient eligible lines: train={len(training)}, test={len(testing)}")

    scorer = make_language_model(training, upstream.ALPHABET)
    glyph_map = load_glyph_map(TABLE)
    modes = ("deck_only", "deck_plus_caesar_trigram")
    aggregate = {
        mode: {"lines": 0, "letters": 0, "edits": 0, "exact_lines": 0,
               "boundary_tp": 0, "predicted_boundaries": 0, "true_boundaries": 0,
               "no_path": 0}
        for mode in modes
    }
    per_seed = []

    for seed in SEEDS:
        # Per-seed metrics must start from zero; copying aggregate here made
        # later rows cumulative and therefore falsely look like seed-level data.
        local = {
            mode: {key: 0 for key in aggregate[mode]}
            for mode in modes
        }
        for line_index, plaintext in enumerate(testing):
            random.seed(seed * 1000 + line_index)
            emitted_tokens = upstream.encrypt_naibbe(
                plaintext, upstream.naibbe_tables, upstream.placeholder_to_glyph,
                use_78=True,
            )
            ciphertext = upstream.respace_line(
                " ".join(emitted_tokens), upstream.SPACE_REMOVAL_RATE
            )
            glyph_stream = "".join(ciphertext.split())
            truth_boundaries = boundary_positions(emitted_tokens)

            for mode in modes:
                language = scorer if mode == "deck_plus_caesar_trigram" else None
                path = decode_stream(
                    glyph_stream, glyph_map, language_logprob=language,
                    retry_cap=RETRY_CAP, beam_width=BEAM_WIDTH,
                    initial_context="^^",
                )
                state = local[mode]
                state["lines"] += 1
                state["letters"] += len(plaintext)
                if path is None:
                    state["no_path"] += 1
                    state["edits"] += len(plaintext)
                    predicted = ""
                    predicted_tokens = ()
                else:
                    predicted = path.text
                    predicted_tokens = path.glyph_tokens
                    state["edits"] += edit_distance(plaintext, predicted)
                    state["exact_lines"] += int(predicted == plaintext)
                tp, pred_n, true_n = boundary_counts(predicted_tokens, emitted_tokens)
                state["boundary_tp"] += tp
                state["predicted_boundaries"] += pred_n
                state["true_boundaries"] += true_n

        per_seed.append({"seed": seed, "results": local})
        for mode in modes:
            for key, value in local[mode].items():
                aggregate[mode][key] += value

    summary = {}
    for mode, values in aggregate.items():
        precision = values["boundary_tp"] / values["predicted_boundaries"] if values["predicted_boundaries"] else 0.0
        recall = values["boundary_tp"] / values["true_boundaries"] if values["true_boundaries"] else 0.0
        summary[mode] = {
            **values,
            "letter_error_rate": values["edits"] / values["letters"],
            "exact_line_rate": values["exact_lines"] / values["lines"],
            "glyph_boundary_precision": precision,
            "glyph_boundary_recall": recall,
            "glyph_boundary_f1": (2 * precision * recall / (precision + recall)) if precision + recall else 0.0,
        }

    print(json.dumps({
        "design": "Pinned 78-card Naibbe encoder; Caesar-only trigram training; Virgil Aeneid held-out test; identical ciphertext and stateful inverse settings for both modes.",
        "training": {"author": "Caesar", "work": "De Bello Gallico", "eligible_lines": len(training), "sha256": sha(TRAIN)},
        "test": {"author": "Virgil", "work": "Aeneid", "eligible_lines": len(testing), "sha256": sha(TEST)},
        "encoder": {"upstream_commit": "5145f526b52741a6dca14201147f687e62c7162e", "source_sha256": sha(UPSTREAM), "table_sha256": sha(TABLE)},
        "inverse": {"retry_cap": RETRY_CAP, "beam_width": BEAM_WIDTH, "initial_context": "^^"},
        "seeds": SEEDS,
        "results": summary,
        "per_seed": per_seed,
        "limitations": [
            "This is a small implementation pilot (10 held-out lines x 3 seeds), not a numbered experiment.",
            "The inverse is Viterbi/beam-pruned and retry-capped at 2, versus up to 10,000 attempts in the upstream encoder.",
            "The deck-state model tracks class counts, not the exact shuffled card order.",
            "Original plaintext word spaces are removed by the encoder and cannot be recovered from this channel.",
            "Glyph-token boundary F1 is measured against the actual emitted glyph segmentation; ciphertext whitespace boundaries are not treated as plaintext word boundaries.",
            "Do not transfer any result to Voynich without frozen settings and independent blind validation."
        ]
    }, sort_keys=True, indent=2))


if __name__ == "__main__":
    main()
