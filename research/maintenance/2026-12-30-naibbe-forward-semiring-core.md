# Naibbe forward semiring: first exact primitive

Date: 2026-12-30

## Purpose

Add a small, independently testable log-semiring primitive for a future
forward dynamic program. When two paths reach the same complete future-relevant
state, their probability masses must be combined with log-sum-exp, not reduced
to the maximum as in Viterbi.

## What this change implements

- Stable `logsumexp`, including empty input, negative infinity, and large
  finite log weights.
- `merge_log_masses` to aggregate incoming path weights by destination state.
- `forward_layer` to propagate one layer of a weighted acyclic state graph,
  summing parallel and convergent paths.
- Tests proving that convergent path masses are added rather than maxed.

## What it does not implement

This is **not yet a Naibbe forward decoder** and makes no claim about Voynich
plaintext. It does not construct the encoder transition graph, model the
finite-deck retries, account for the 10,000-attempt fallback, or integrate a
language model.

## Required complete state before integration

A state key must preserve every quantity that can affect future transitions:
at minimum ciphertext offset, remaining deck composition (and physical card
identity if class marginalization is not proven valid), retry/fallback status,
language-model context (last two plaintext characters for a trigram model),
and enough respacing/terminal information to apply the forced final singleton
correctly. If any future-relevant variable is omitted, merging states is not
exact.

## Next validation gates

1. Build a tiny finite-deck encoder with a deliberately small deck and a
   bounded retry count.
2. Enumerate every complete path independently and compare exact total mass
   per terminal state with repeated `forward_layer` propagation.
3. Compare Viterbi max mass against forward summed mass on the same graph.
4. Only then substitute the pinned 78-card transition rules and measure state
   growth before attempting corpus-scale decoding.
5. Separately test class-count state aggregation against physical-card identity.

## Interpretation

Passing these tests validates only the generic log-semiring primitive. It is
not evidence for or against Naibbe as an explanation of the Voynich manuscript.
