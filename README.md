# Word Ladder Blitz: Fastest Exact Python Solver

My entry for make.fun's
[Word Ladder Blitz: Fastest Exact Python Solver](https://make.fun/bounty/u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242)
($35.88 pool, top 5).

[![make.fun · u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242](https://make.fun/badge/u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242.svg)](https://make.fun/bounty/u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242)
[![rank](https://make.fun/badge/u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242/him6794/makefun-word-ladder-bec26242/rank.svg)](https://make.fun/bounty/u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242)
[![reward](https://make.fun/badge/u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242/him6794/makefun-word-ladder-bec26242/reward.svg)](https://make.fun/bounty/u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242?utm_source=github&utm_medium=readme&utm_campaign=u-kiencx-word-ladder-blitz-fastest-exact-python-solver-bec26242)

## Approach

`main.py` solves each case by bidirectional BFS over the word
graph. The dictionary is indexed once per case with wildcard
buckets — for every word and every position, a key with `*` in
that position maps to the words differing only there — so the
neighbours of any word are L bucket lookups instead of a scan of
the whole dictionary. BFS expands the smaller frontier from the
start and from the target alternately, stops as soon as the sum
of the two depths can no longer beat the best meeting found, and
returns `-1` when the frontiers exhaust without meeting. It reads
each `/input/<id>.in` and writes `/output/<id>.out`, honouring
`MAKEFUN_INPUT_DIR` / `MAKEFUN_OUTPUT_DIR`. Verified against all
4 public examples; the practice file with a 20,000-word
dictionary solves in ~130 ms. License: MIT — see `LICENSE`.
