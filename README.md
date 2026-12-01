# Tiny Checkers — a 4 KB checkers engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/quick-kestrel-50/tiny-checkers/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/quick-kestrel-50/tiny-checkers/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine in a single `main.py` (under 4,096 bytes, Python standard library only) for the make.fun "strongest checkers engine in 4 KB" competition. It plays the house ladder through the env: bitboard-free alpha-beta with a transposition table, killer moves, history heuristic, late-move reductions and capture quiescence, under a fixed node budget (never a clock, so replays are deterministic). The evaluation is material plus piece-square tables with a trade bonus that grows as pieces come off. Local practice trials measure around Elo 1100–1170.

## Run

`python3 main.py` with `MAKEFUN_ENV_URL` pointing at the trial env.
