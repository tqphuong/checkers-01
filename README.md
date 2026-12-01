# Checkers-01 — a tiny checkers engine in 4 KB of Python

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/tqphuong/checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/tqphuong/checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

An entry for make.fun's **tiny-checkers-01-run-20261201** bounty: the strongest
checkers engine in 4,096 bytes of Python. `main.py` is the whole engine —
alpha-beta search with a transposition table and quiescence through forced
captures, to a fixed 20,000-node budget per move (never a clock, so trials
replay move for move). It plays the house ladder through the env at
`MAKEFUN_ENV_URL` and exits when the trial is done.

- Local practice trials (kit trial-0, official scorer): **Elo 1145** (8W 9D 7L)
  and **1138** (5W 14D 5L) on repeat runs.
- My referral link: https://make.fun/r/3ccwy03x
