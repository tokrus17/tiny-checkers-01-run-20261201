# Tiny Checkers Engine

[![bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/tokrus17/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/tokrus17/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

The strongest checkers engine in 4 KB of Python: English draughts (8x8) with
bitboard move generation (compulsory captures, multi-jumps, crowning ends the
move), negamax alpha-beta with iterative deepening to a fixed node budget, a
transposition table, killer/history move ordering, capture-only quiescence,
and a material + piece-square evaluation.

`main.py` (Python 3.13 standard library only) talks to the make.fun env at
`MAKEFUN_ENV_URL` and plays up to 24 games a trial. Deterministic: a fixed
node budget, no clock, no randomness, no model calls.

MIT licensed.
