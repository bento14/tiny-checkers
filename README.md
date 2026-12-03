# checkers-4k-v2

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/bento14/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/bento14/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A compact 8x8 English draughts engine that fits in 4 KB of Python, built
for the make.fun contest "The strongest checkers engine in 4 KB of
Python". It plays the full game — forced captures, multi-jumps,
kinging, and the win/loss/draw rules — through one small entry point.

## Files

- `main.py` — the whole engine, shipped as a compressed (LZMA) build of
  the readable `engine.py`, produced with `makefun compress` so the
  submission stays under the 4 KB file cap.
- `engine.py` — the readable source `main.py` was packed from; it is not
  part of the submitted snapshot.

## How it plays

The board is held as bitboards, which makes move generation and capture
detection cheap. On top of that sits an alpha-beta search with principal
variation search, a transposition table that is kept alive from one move
to the next, killer and history move ordering, capture extension, and
iterative deepening. Search stops after a fixed budget of 4000 nodes per
move — never on a clock — so every game replays exactly the same way.

The score combines material (a man 100, a king 130, with the king value
climbing as the board empties), piece-square terms, a trade term that
pays the side ahead more as pieces leave, and a mobility term. The
engine only talks to the contest environment at `MAKEFUN_ENV_URL` and
never calls a model.

## Local grading

Measured against the local grader, this v2 build averages Elo ~1112
across three trials, up from v1's 884, with zero games lost on time and
bit-identical deterministic replays.
