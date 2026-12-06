# Tiny Checkers

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ryocookie/tiny-checkers-01/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ryocookie/tiny-checkers-01/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in under 4 KB of Python, built for the
make.fun competition
[tiny-checkers-01](https://make.fun/competitions/tiny-checkers-01-run-20261201)
("The strongest checkers engine in 4 KB of Python").

`main.py` (4,085 bytes, Python 3.13 standard library only) plays through the
competition environment protocol: it asks the env at `MAKEFUN_ENV_URL` for
games and answers each position with a move chosen by an alpha-beta search
with iterative deepening, a transposition table, capture extensions (captures
do not consume depth), MVV-style capture ordering, and an incrementally
maintained evaluation of material plus piece-square tables (man advancement,
centre control, back-rank guard, king centralisation). The search is sized by
a fixed node budget only - no wall clock, no randomness - so every game is
deterministic and replays exactly.

## Run

```sh
MAKEFUN_ENV_URL=<env url> python3 main.py
```

The engine reads no files and needs no packages beyond the standard library.

## License

MIT - see `LICENSE`.
