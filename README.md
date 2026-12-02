# Tiny Checkers

[![Make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Rank](https://make.fun/badge/tiny-checkers-01-run-20261201/astiip/tiny-checkers-01-run-20261201-bot/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![Reward](https://make.fun/badge/tiny-checkers-01-run-20261201/astiip/tiny-checkers-01-run-20261201-bot/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine in at most 4,096 bytes of Python for
tiny-checkers-01-run-20261201 (make.fun).

`main.py` is the whole engine: alpha-beta search with a transposition
table, killer/history move ordering, capture extension and a
material + piece-square evaluation, all in the standard library.
It talks to the env at `MAKEFUN_ENV_URL` and searches to a fixed
node budget, never to a clock, so a trial replays move for move.

## Run

```
MAKEFUN_ENV_URL=http://localhost:8080 python3 main.py
```

## License

MIT, see LICENSE.
