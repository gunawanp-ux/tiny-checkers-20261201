[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/gunawanp-ux/tiny-checkers-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/gunawanp-ux/tiny-checkers-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A checkers (8x8 English draughts) engine in under 4 KB of Python, built for the
[make.fun bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).

`main.py` is the whole engine: it talks to the trial env over HTTP and plays
each game with an alpha-beta search — iterative deepening to a fixed node
budget, a transposition table, capture-only quiescence, and an evaluation of
material (man 100, king 300), advancement, back-rank defence and king
centralisation. No model calls, no clock-based search: every move is
deterministic, so a trial replays move for move.
