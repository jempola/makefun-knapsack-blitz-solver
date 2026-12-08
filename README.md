# 0/1 Knapsack Blitz — Fastest Solver Wins

[![make.fun](https://make.fun/badge/competition/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![make.fun rank](https://make.fun/badge/rank/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)
[![make.fun reward](https://make.fun/badge/reward/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313)

Exact 0/1 knapsack solver in Python 3.13, standard library only, built for
[make.fun](https://make.fun/bounty/u-hamsyh-0-1-knapsack-blitz-fastest-solver-wins-ccf0b313).

`main.py` reads the batch from `/input/<id>.in` (the only file in `/input`)
and writes one optimal total value per case to `/output/<id>.out`. Per case
it picks the cheapest exact method the task guarantees: all-items-fit,
DP over capacities, DP over values, or meet in the middle (with a
Pareto-frontier fallback). DP transitions use C-level `map(max/min, ...)`
and the whole input is parsed in one `map(int, data.split())` pass.
