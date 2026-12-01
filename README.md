# checkers-4k

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/bento14/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/bento14/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers (8x8 English draughts) engine in 4 KB of Python for the
make.fun competition "The strongest checkers engine in 4 KB of Python".

`main.py` is the whole engine: bitboards, alpha-beta search with a
transposition table, killer/history move ordering and capture extension,
iterative deepening under a fixed node budget (never a clock, so replays
are deterministic). It talks to the contest env at `MAKEFUN_ENV_URL`
only and makes no model calls.

Run locally against the kit env (see the kit's `RULES.txt`).
