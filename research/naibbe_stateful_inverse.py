"""Stateful inverse transitions for the pinned Naibbe v2 finite-deck encoder.

This module models one-card unigrams, two-card bigram attempts, ambiguity
rejection, retries, and deck recycling. Search is deliberately bounded by
retry_cap and beam_width; it is a Viterbi approximation, not an exact posterior.
"""
from __future__ import annotations

import csv
import math
from dataclasses import dataclass
from pathlib import Path
from typing import Callable, Iterable

from naibbe_respacing_exact import (
    BIGRAM_PROBABILITY as RESPACING_BIGRAM_PROB,
    UNIGRAM_PROBABILITY as RESPACING_UNIGRAM_PROB,
    score_chunk_lengths,
)

DEFAULT_DECK = {
    "alpha": 28, "beta1": 14, "beta2": 11,
    "beta3": 11, "gamma1": 7, "gamma2": 7,
}
TABLES = tuple(DEFAULT_DECK)
MAX_BIGRAM_RETRIES = 10_000
# Upstream tries at most 10,000 total bigram attempts; after 9,999 rejects,
# the 10,000th attempt is the final successful candidate (or fallback).
MAX_SUCCESSFUL_REJECTIONS = MAX_BIGRAM_RETRIES - 1


def respacing_chunk_logprob(chunk_length: int, terminal: bool = False) -> float:
    """Compatibility wrapper around the independently tested exact prior."""
    if chunk_length == 1:
        # Score one nonterminal singleton decision. decode_stream subtracts
        # this once if it ends the stream, because the encoder forces the
        # final remaining singleton (probability 1, not 17/36).
        return math.log(RESPACING_UNIGRAM_PROB)
    if chunk_length == 2 and not terminal:
        return math.log(RESPACING_BIGRAM_PROB)
    raise ValueError("chunks must be one or two letters; terminal bigrams are invalid")


def load_glyph_map(csv_path: str | Path) -> dict[str, str]:
    with open(csv_path, newline="", encoding="utf-8-sig") as handle:
        rows = csv.DictReader(handle)
        return {row["code"]: row["glyphs"] for row in rows}


def _parts(code: str) -> tuple[str, str, str]:
    state, table, letter = code.split("_", 2)
    return state, table, letter


@dataclass(frozen=True)
class Unigram:
    table: str
    letter: str


@dataclass(frozen=True)
class Bigram:
    first_table: str
    second_table: str
    first_letter: str
    second_letter: str


@dataclass(frozen=True)
class Path:
    score: float
    state: tuple[int, ...]
    text: str
    last: str
    glyph_tokens: tuple[str, ...] = ()
    last_chunk_length: int = 0


def build_catalog(glyph_map: dict[str, str]):
    """Build the exact unigram and ambiguity catalog used by Naibbe v2."""
    unigrams: dict[str, list[Unigram]] = {}
    prefixes: dict[tuple[str, str], str] = {}
    suffixes: dict[tuple[str, str], str] = {}
    unigram_glyphs = set()

    for code, glyph in glyph_map.items():
        state, table, letter = _parts(code)
        if state == "unigram":
            unigrams.setdefault(glyph, []).append(Unigram(table, letter))
            unigram_glyphs.add(glyph)
        elif state == "prefix":
            prefixes[(table, letter)] = glyph
        elif state == "suffix":
            suffixes[(table, letter)] = glyph

    bigram_catalog: dict[str, set[tuple[str, str]]] = {}
    for (first_table, first_letter), first_glyph in prefixes.items():
        for (second_table, second_letter), second_glyph in suffixes.items():
            glyph = first_glyph + second_glyph
            first_code = f"prefix_{first_table}_{first_letter}"
            second_code = f"suffix_{second_table}_{second_letter}"
            bigram_catalog.setdefault(glyph, set()).add((first_code, second_code))

    accepted: dict[str, Bigram] = {}
    for glyph, pairs in bigram_catalog.items():
        if glyph in unigram_glyphs or len(pairs) != 1:
            continue
        first_code, second_code = next(iter(pairs))
        _, first_table, first_letter = _parts(first_code)
        _, second_table, second_letter = _parts(second_code)
        accepted[glyph] = Bigram(
            first_table, second_table, first_letter, second_letter
        )

    # For every possible plaintext pair, enumerate class pairs that the
    # upstream encoder rejects (unigram collision or non-unique bigram split).
    alphabet = sorted({letter for _, letter in prefixes})
    rejected: dict[str, set[tuple[str, str]]] = {}
    for first_letter in alphabet:
        for second_letter in alphabet:
            key = first_letter + second_letter
            bad = set()
            for first_table in TABLES:
                for second_table in TABLES:
                    glyph = (prefixes[(first_table, first_letter)] +
                             suffixes[(second_table, second_letter)])
                    if glyph in unigram_glyphs or len(bigram_catalog[glyph]) != 1:
                        bad.add((first_table, second_table))
            rejected[key] = bad

    return unigrams, accepted, rejected, unigram_glyphs, bigram_catalog


def _validate_state(state: dict[str, int], initial: dict[str, int]):
    if set(state) != set(initial):
        raise ValueError("state classes do not match initial deck")
    if any(type(value) is not int or value < 0 for value in state.values()):
        raise ValueError("remaining counts must be non-negative integers")
    if sum(state.values()) > sum(initial.values()):
        raise ValueError("remaining deck exceeds initial deck")


def draw(state: dict[str, int], deck_class: str,
         initial: dict[str, int] = DEFAULT_DECK):
    """Marginal class draw; a fresh independent deck is used after exhaustion."""
    _validate_state(state, initial)
    current = dict(initial) if sum(state.values()) == 0 else dict(state)
    total = sum(current.values())
    count = current.get(deck_class, 0)
    if count <= 0:
        raise ValueError(f"deck class unavailable: {deck_class}")
    current[deck_class] -= 1
    return current, math.log(count / total)


def draw_pair(state: dict[str, int], first: str, second: str,
              initial: dict[str, int] = DEFAULT_DECK):
    state, first_score = draw(state, first, initial)
    state, second_score = draw(state, second, initial)
    return state, first_score + second_score


def _prune_frontier(frontier, width):
    best = {}
    for state, score, retries in frontier:
        key = (tuple(state[k] for k in state), retries)
        if key not in best or score > best[key][1]:
            best[key] = (dict(state), score, retries)
    return sorted(best.values(), key=lambda item: item[1], reverse=True)[:width]


def bigram_paths(state: dict[str, int], accepted_pair: tuple[str, str],
                 rejected_pairs: Iterable[tuple[str, str]],
                 initial: dict[str, int] = DEFAULT_DECK,
                 retry_cap: int = MAX_SUCCESSFUL_REJECTIONS, beam_width: int = 128):
    """Enumerate successful bigram paths after 0..retry_cap rejected attempts.

    retry_cap counts rejected attempts, not total attempts. The pinned
    upstream loop permits at most 10,000 total attempts, so its final
    successful attempt can follow at most 9,999 rejections. The upstream
    all-rejected fallback after 10,000 failures is not represented here.

    Each rejected attempt consumes two cards. The accepted attempt consumes
    two more cards. Draws reset the deck exactly between any two cards when
    the preceding draw exhausted it, including inside a pair.
    """
    if retry_cap < 0 or beam_width < 1:
        raise ValueError("retry_cap must be >= 0 and beam_width must be positive")
    _validate_state(state, initial)
    if any(first not in initial or second not in initial
           for first, second in rejected_pairs):
        rejected_pairs = tuple(
            (first, second) for first, second in rejected_pairs
            if first in initial and second in initial
        )
    rejected_pairs = tuple(rejected_pairs)
    frontier = [(dict(state), 0.0, 0)]
    completed = []

    for retry_count in range(retry_cap + 1):
        next_frontier = []
        for current, score, _ in frontier:
            try:
                final_state, final_score = draw_pair(
                    current, accepted_pair[0], accepted_pair[1], initial
                )
            except ValueError:
                # This class-pair is impossible from the remaining deck state.
                final_state = None
            if final_state is not None:
                completed.append((final_state, score + final_score, retry_count))

            if retry_count == retry_cap:
                continue
            for rejected_pair in rejected_pairs:
                try:
                    rejected_state, rejected_score = draw_pair(
                        current, rejected_pair[0], rejected_pair[1], initial
                    )
                except ValueError:
                    # Do not assign probability to a card class that is absent.
                    continue
                next_frontier.append((
                    rejected_state, score + rejected_score, retry_count + 1
                ))
        frontier = _prune_frontier(next_frontier, beam_width)
        if not frontier:
            break

    return sorted(completed, key=lambda item: item[1], reverse=True)[:beam_width]


def decode_stream(glyph_stream: str, glyph_map: dict[str, str],
                  language_logprob: Callable[[str, str], float] | None = None,
                  initial: dict[str, int] = DEFAULT_DECK,
                  retry_cap: int = MAX_SUCCESSFUL_REJECTIONS, beam_width: int = 128):
    """Viterbi-decode a concatenated glyph stream (ciphertext spaces removed).

    Returns the best Path or None. Glyph-token boundaries are inferred jointly
    with letters and finite-deck depletion. Original plaintext word spaces are
    not recoverable from this channel: the pinned encoder removes them before
    respacing into one- and two-letter chunks.
    """
    if language_logprob is None:
        language_logprob = lambda _previous, _next: 0.0
    # Ciphertext whitespace may be deleted or spuriously inserted; parse the
    # continuous glyph stream rather than treating those marks as plaintext spaces.
    glyph_stream = "".join(glyph_stream.split())
    unigrams, bigrams, rejected, _, _ = build_catalog(glyph_map)
    glyphs = sorted(set(unigrams) | set(bigrams), key=lambda value: (-len(value), value))
    keys = tuple(initial)
    start_state = tuple(initial[key] for key in keys)
    paths_by_offset: dict[int, list[Path]] = {
        0: [Path(0.0, start_state, "", "")]
    }

    for offset in range(len(glyph_stream)):
        current_paths = paths_by_offset.get(offset, [])
        if not current_paths:
            continue
        for glyph in glyphs:
            if not glyph_stream.startswith(glyph, offset):
                continue
            end = offset + len(glyph)
            expanded = paths_by_offset.setdefault(end, [])
            for path in current_paths:
                state = dict(zip(keys, path.state))
                for candidate in unigrams.get(glyph, ()):
                    try:
                        post, deck_score = draw(state, candidate.table, initial)
                    except ValueError:
                        # An unavailable class is an impossible route, not a
                        # fatal decoder error. Other candidate paths may survive.
                        continue
                    lp = (path.score + deck_score
                          + respacing_chunk_logprob(1)
                          + language_logprob(path.last, candidate.letter))
                    expanded.append(Path(
                        lp, tuple(post[key] for key in keys),
                        path.text + candidate.letter, candidate.letter,
                        path.glyph_tokens + (glyph,), 1
                    ))

                candidate = bigrams.get(glyph)
                if candidate is not None:
                    pair = (candidate.first_table, candidate.second_table)
                    bad = rejected[candidate.first_letter + candidate.second_letter]
                    for post, deck_score, _retry_count in bigram_paths(
                        state, pair, bad, initial, retry_cap, beam_width
                    ):
                        first_lp = language_logprob(path.last, candidate.first_letter)
                        second_lp = language_logprob(candidate.first_letter,
                                                     candidate.second_letter)
                        expanded.append(Path(
                            (path.score + deck_score
                             + respacing_chunk_logprob(2)
                             + first_lp + second_lp),
                            tuple(post[key] for key in keys),
                            path.text + candidate.first_letter + candidate.second_letter,
                            candidate.second_letter,
                            path.glyph_tokens + (glyph,), 2
                        ))
            terminal_offset = end == len(glyph_stream)
            paths_by_offset[end] = sorted(
                _dedupe_paths(expanded, keys),
                key=lambda item: (
                    item.score - math.log(RESPACING_UNIGRAM_PROB)
                    if terminal_offset and item.last_chunk_length == 1
                    else item.score
                ), reverse=True
            )[:beam_width]

    finals = paths_by_offset.get(len(glyph_stream), [])
    if not finals:
        return None
    best = max(
        finals,
        key=lambda item: (
            item.score - math.log(RESPACING_UNIGRAM_PROB)
            if item.last_chunk_length == 1 else item.score
        )
    )
    if best.last_chunk_length == 1:
        return Path(best.score - math.log(RESPACING_UNIGRAM_PROB),
                    best.state, best.text, best.last, best.glyph_tokens,
                    best.last_chunk_length)
    return best


def _dedupe_paths(paths, keys):
    best = {}
    for path in paths:
        identity = (path.state, path.last, path.last_chunk_length)
        previous = best.get(identity)
        if previous is None or path.score > previous.score:
            best[identity] = path
    return list(best.values())


def decode_continuous_stream(glyph_stream: str, glyph_map: dict[str, str],
                             language_logprob: Callable[[str, str], float] | None = None,
                             initial: dict[str, int] = DEFAULT_DECK,
                             retry_cap: int = MAX_SUCCESSFUL_REJECTIONS, beam_width: int = 128):
    """Explicitly decode one continuous stream without line-boundary resets."""
    return decode_stream(
        glyph_stream, glyph_map, language_logprob, initial, retry_cap, beam_width
    )


def decode_lines(lines: Iterable[str], glyph_map: dict[str, str],
                 language_logprob: Callable[[str, str], float] | None = None,
                 initial: dict[str, int] = DEFAULT_DECK,
                 retry_cap: int = MAX_SUCCESSFUL_REJECTIONS, beam_width: int = 128) -> list[Path | None]:
    """Decode encoder-style lines independently, resetting the deck per line.

    The pinned upstream file driver calls its encoder once per input line;
    each call initializes a fresh deck. Do not concatenate lines before
    decoding. Each returned Path has a line-local score and final deck state.
    """
    return [
        decode_stream(line, glyph_map, language_logprob, initial, retry_cap, beam_width)
        for line in lines
    ]
