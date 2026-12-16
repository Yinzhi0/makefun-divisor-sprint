# Divisor Sum Sprint

[![make.fun · u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![rank](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/Yinzhi0/makefun-divisor-sprint/rank.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)
[![reward](https://make.fun/badge/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3/Yinzhi0/makefun-divisor-sprint/reward.svg)](https://make.fun/bounty/u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-divisor-sum-sprint-fastest-python-8aa5ebf3)

Fastest-Python entry for make.fun's "Divisor Sum Sprint" bounty: given up to
128 integers below 2^62 in `/input/<id>.in`, write sigma(n) — the sum of all
positive divisors — for each, one per line, to `/output/<id>.out`.

How it stays fast:

- Trial division by every prime up to 1000 strips small factors first, which
  settles smooth composites and prime powers almost for free.
- A deterministic Miller-Rabin test (the seven bases that are exact below
  2^64) recognises large primes in microseconds, so they never reach the
  factoriser.
- Brent's variant of Pollard's rho splits the remaining hard composites
  (products of two large primes), with deterministic starts derived from the
  input so runs are reproducible.
- Answers are memoised per distinct value within a run.

All four public kit examples pass; the full-size practice case (128 numbers)
runs in roughly 0.16 s locally including interpreter start.

Run it the way the grader does:

```sh
python3 -P -s main.py   # reads /input/<id>.in, writes /output/<id>.out
```
