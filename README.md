# tiny-checkers-01

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/pengpengliu1212-art/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/pengpengliu1212-art/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB deterministic English-draughts engine for the make.fun
[tiny-checkers-01 bounty](https://make.fun/bounty/tiny-checkers-01-run-20261201).
`main.py` is the whole entry: alpha-beta search with a transposition table,
forced-capture move generation and a material/position evaluator, in
3,605 bytes of Python 3.13 standard library.

It reads the game from the competition env (`MAKEFUN_ENV_URL`), as the kit
describes. Licensed MIT; see LICENSE.
