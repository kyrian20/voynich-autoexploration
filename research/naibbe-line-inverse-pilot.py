#!/usr/bin/env python3
"""Line-level, ambiguity-preserving inverse probe for pinned Naibbe v2.

This is a falsification/control pipeline, not a Voynich decipherment.
Unlike naibbe-voynich-application.py, it removes EVA spaces before inversion
and retains every plaintext alternative for each emitted glyph token.
"""
import hashlib
import importlib.util
import contextlib
import io
import json
import math
import pathlib
import random
import re
from collections import Counter, defaultdict
from functools import lru_cache

ROOT = pathlib.Path(__file__).resolve().parents[1]
SRC = ROOT / "research/vendor/naibbe-v2-5145f526.py"
TRAIN = ROOT / "data/reference_corpora/latin/caesar_de_bello_gallico_latin.txt"
EVA = ROOT / "data/transcriptions/eva_zl3b.txt"
SEEDS = (19, 2706, 20261225)

spec = importlib.util.spec_from_file_location("naibbe_pinned", SRC)
mod = importlib.util.module_from_spec(spec)
# The pinned upstream module prints a diagnostic during import; keep stdout JSON-only.
with contextlib.redirect_stdout(io.StringIO()):
    spec.loader.exec_module(mod)


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def read_training():
    rows = []
    for line in TRAIN.read_text(encoding="utf-8", errors="replace").splitlines():
        s = mod.clean_line(line)
        if 35 <= len(s) <= 220 and len(set(s)) > 8 and set(s) <= set(mod.ALPHABET):
            rows.append(s)
    return rows[:500]


def build_models(training):
    tri, bi = Counter(), Counter()
    alphabet = set(mod.ALPHABET) | {"$"}
    for s in training:
        x = "^^" + s + "$"
        for i in range(2, len(x)):
            tri[x[i-2:i+1]] += 1
            bi[x[i-2:i]] += 1

    def lm_log(ctx, char):
        return math.log((tri[ctx[-2:] + char] + 0.25) /
                        (bi[ctx[-2:]] + 0.25 * len(alphabet)))

    weights = mod.CARD_WEIGHTS[True]
    denom = sum(weights.values())
    inverse = defaultdict(list)

    def add(token, plain, probability):
        if token and probability > 0:
            inverse[token].append((plain, math.log(probability)))

    for letter in mod.ALPHABET:
        for deck in mod.TABLES:
            glyph = mod.placeholder_to_glyph.get(f"unigram_{deck}_{letter}")
            if glyph:
                add(glyph, letter, weights[deck] / denom)

    for token, pairs in mod.bigram_catalog.items():
        if token in mod.unigram_glyphs:
            continue
        for primary, secondary in pairs:
            a = primary.rsplit("_", 1)[1]
            b = secondary.rsplit("_", 1)[1]
            d1, d2 = primary.split("_")[1], secondary.split("_")[1]
            p = (weights[d1] / denom) * (
                (weights[d2] - (1 if d1 == d2 else 0)) / (denom - 1)
            )
            add(token, a + b, p)

    # Deduplicate exact alternatives, but deliberately retain ambiguous ones.
    inverse = {
        token: sorted(set(options))
        for token, options in inverse.items()
    }
    return inverse, lm_log


def transitions(cipher, inverse, pos):
    for token, options in inverse.items():
        if cipher.startswith(token, pos):
            for plain, logp in options:
                yield pos + len(token), plain, logp


def count_complete_paths(cipher, inverse):
    @lru_cache(maxsize=None)
    def visit(pos):
        if pos == len(cipher):
            return 1
        return sum(visit(end) for end, _, _ in transitions(cipher, inverse, pos))
    return visit(0)


def sample_uniform(cipher, inverse, rng):
    """Sample uniformly over complete tokenization AND plaintext alternatives."""
    @lru_cache(maxsize=None)
    def completions(pos):
        if pos == len(cipher):
            return 1
        return sum(completions(end) for end, _, _ in transitions(cipher, inverse, pos))

    if completions(0) == 0:
        return None
    pos, out = 0, []
    while pos < len(cipher):
        choices = []
        for end, plain, _ in transitions(cipher, inverse, pos):
            n = completions(end)
            if n:
                choices.append((end, plain, n))
        ticket = rng.randrange(sum(x[2] for x in choices))
        for end, plain, n in choices:
            if ticket < n:
                out.append(plain)
                pos = end
                break
            ticket -= n
    return "".join(out)


def viterbi(cipher, inverse, lm_log, mode):
    """Best complete line path. 'language' combines deck prior and Latin LM."""
    n = len(cipher)
    dp = [dict() for _ in range(n + 1)]
    dp[0]["^^"] = (0.0, "")
    for pos in range(n):
        if not dp[pos]:
            continue
        for ctx, (score, output) in list(dp[pos].items()):
            for end, plain, logp in transitions(cipher, inverse, pos):
                new_score = score + (logp if mode in ("crypto", "language") else 0.0)
                new_ctx = ctx
                if mode == "language":
                    for char in plain:
                        new_score += lm_log(new_ctx, char)
                        new_ctx = (new_ctx + char)[-2:]
                else:
                    for char in plain:
                        new_ctx = (new_ctx + char)[-2:]
                candidate = (new_score, output + plain)
                old = dp[end].get(new_ctx)
                if old is None or candidate[0] > old[0] or (
                    candidate[0] == old[0] and candidate[1] < old[1]
                ):
                    dp[end][new_ctx] = candidate
    values = list(dp[n].values())
    return max(values, key=lambda x: (x[0], x[1]))[1] if values else None


def read_eva_p0():
    rows = []
    for raw in EVA.read_text(encoding="utf-8", errors="replace").splitlines():
        m = re.match(r"^<(f\d+[rv]\d*)\.(\d+),([^>]*)>\s*(.*)$", raw)
        if not m:
            continue
        folio, line_no, flags, body = m.groups()
        if "P0" not in flags:
            continue
        tokens = re.findall(
            r"(?<![A-Za-z])[a-z]+(?![A-Za-z])",
            re.sub(r"<[^>]*>|[{}\[\]]", " ", body.lower())
        )
        if len(tokens) >= 3:
            rows.append({"folio": folio, "line": int(line_no), "tokens": tokens})
    return rows[:40]


def main():
    training = read_training()
    inverse, lm_log = build_models(training)
    lines = read_eva_p0()
    modes = ("uniform", "crypto", "language")
    results = []
    rngs = {seed: random.Random(seed) for seed in SEEDS}

    for row in lines:
        # EVA word separators are not treated as known plaintext boundaries.
        cipher = "".join(row["tokens"])
        paths = count_complete_paths(cipher, inverse)
        decoded = {mode: [] for mode in modes}
        for seed in SEEDS:
            decoded["uniform"].append(sample_uniform(cipher, inverse, rngs[seed]))
        decoded["crypto"] = [viterbi(cipher, inverse, lm_log, "crypto")]
        decoded["language"] = [viterbi(cipher, inverse, lm_log, "language")]
        results.append({
            "folio": row["folio"], "line": row["line"],
            "eva_tokens": len(row["tokens"]), "cipher_glyph_chars": len(cipher),
            "complete_inverse_paths": str(paths),
            "uniform_samples": decoded["uniform"],
            "crypto_best": decoded["crypto"][0],
            "language_best": decoded["language"][0],
            "has_complete_path": paths > 0,
        })

    token_count = sum(len(x["tokens"]) for x in lines)
    glyph_count = sum(sum(len(t) for t in x["tokens"]) for x in lines)
    summary = {
        "task": "line-level Naibbe v2 inverse probe; EVA spaces removed before inversion",
        "upstream_commit": "5145f526b52741a6dca14201147f687e62c7162e",
        "training": {
            "author": "Caesar", "work": "De Bello Gallico",
            "lines": len(training), "sha256": sha(TRAIN),
        },
        "test": {
            "source": "ZL3b EVA transcription", "lines": len(lines),
            "tokens_before_join": token_count, "glyph_characters": glyph_count,
            "sha256": sha(EVA),
        },
        "inverse": {
            "glyph_token_types": len(inverse),
            "ambiguous_token_types": sum(len({p for p, _ in v}) > 1 for v in inverse.values()),
            "unique_token_types": sum(len({p for p, _ in v}) == 1 for v in inverse.values()),
        },
        "seeds": SEEDS,
        "complete_path_lines": sum(x["has_complete_path"] for x in results),
        "lines_with_no_complete_path": sum(not x["has_complete_path"] for x in results),
        "results": results,
        "limitations": [
            "Exploratory application only; there is no known Voynich plaintext for scoring.",
            "Only glyph tokens emitted by the pinned Naibbe v2 tables are invertible.",
            "All inverse plaintext alternatives are retained; path counts include alternatives.",
            "EVA spaces are removed within each line and are not treated as plaintext word boundaries.",
            "Uniform samples complete inverse paths; crypto ranks by deck probability; language adds Caesar character-trigram likelihood to deck probability.",
            "Language model resets at line boundaries; no folio labels, images, or semantic cribs are used.",
            "A readable-looking candidate is not a decipherment without held-out recovery and independent validation."
        ],
    }
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
