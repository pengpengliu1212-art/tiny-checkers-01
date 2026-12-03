# tiny-checkers-01

A 4 KB deterministic English-draughts engine for the make.fun tiny-checkers-01
bounty. `main.py` is the whole entry: alpha-beta search with a transposition
table, forced-capture move generation and a material/position evaluator, in
3,605 bytes of Python 3.13 standard library.

It reads the game from the competition env (`MAKEFUN_ENV_URL`), as the kit
describes. Licensed MIT; see LICENSE.
