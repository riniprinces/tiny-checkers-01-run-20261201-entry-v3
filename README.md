# Tiny checkers engine v3

[![make.fun](https://make.fun/badge/competition/tiny-checkers-01-run-20261201)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![make.fun](https://make.fun/badge/entry/tiny-checkers-01-run-20261201)](https://make.fun/c/tiny-checkers-01-run-20261201)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A checkers engine in 4 KB of Python for the make.fun competition
[tiny-checkers-01-run-20261201](https://make.fun/c/tiny-checkers-01-run-20261201)
("The strongest checkers engine in 4 KB of Python").

## Engine

`main.py` (4,086 bytes, Python 3.13 standard library only) is the whole
engine. It plays the env protocol (`POST /game`, `/move`) and nothing else.

- 64-bit bitboards, precomputed by arithmetic jump/step generation.
- Iterative deepening with a fixed node budget per move (6,000 nodes with
  20+ pieces, 10,000 with 12–19, 16,000 with 11 or fewer), so play is
  deterministic and well inside the 360 s trial clock.
- Alpha-beta search with a transposition table, TT-move ordering and
  late-move reduction (null-window probe, full re-search when it beats
  alpha), plus quiescence on captures only (cap 14 plies).
- Incremental evaluation carried in each move: material (man 100, king
  300), piece-square tables for men (advancement, centre, back-rank
  guard) and kings (centralisation). A cheap bitboard pre-check skips
  the jump search at quiet nodes.
- Deterministic: fixed node budgets, no clock, no randomness, no model
  calls.

## Local results

- Move generation verified against an independent brute-force 8x8
  reference: 0 mismatches / 8,000 random positions x 2 colours.
- Capture pre-check and incremental evaluation verified: 0 mismatches.
- Practice trial-0 (kit): **Elo 1014** — 3 wins, 14 draws, 7 losses,
  0 time losses, 190 s of the 360 s clock.
- The house baseline (checkers-lite, depth 7) measured on the same
  trial-0: **Elo 591** (1 win, 8 draws, 15 losses, 9 on time). This
  engine beats it by ~420 Elo.

## Files

- `main.py` — the engine (the only file the grader runs).
- `LICENSE` — MIT.
