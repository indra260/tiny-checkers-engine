# Tiny Checkers Engine

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/indra260/tiny-checkers-engine/rank.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/indra260/tiny-checkers-engine/reward.svg)](https://make.fun/competitions/tiny-checkers-01-run-20261201)

A checkers engine (English draughts, 8x8, OpenSpiel dialect) in a single
`main.py` under 4 KB of Python 3.13, standard library only. It plays the
[make.fun Tiny Checkers competition](https://make.fun/competitions/tiny-checkers-01-run-20261201)
through the env at `MAKEFUN_ENV_URL`, up to 24 games a trial.

## Engine

- Alpha-beta search with principal variation search, iterative deepening
  to a fixed node budget per move (never a clock, so trials replay
  byte-identically), quiescence search over all captures, a transposition
  table with mate-distance adjustment, killer-move ordering, and MVV-LVA
  capture ordering.
- Evaluation: material (man 100, king 300), advancement and centre
  piece-square bonuses.
- Deterministic: no randomness, no wall clock in the search; the node
  budget adapts only to how many moves the trial has played so far.

## Run

```sh
python3 -P -s main.py
```

## License

MIT. See [LICENSE](LICENSE).
