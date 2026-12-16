# 32 Road Networks: Fastest Python Shortest Paths

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rayhelsabo954-glitch/road-networks-fastest-python/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/rayhelsabo954-glitch/road-networks-fastest-python/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Multi-source Dijkstra over up to 32 directed weighted road networks, tuned for
least CPU time in pure Python 3.13 (standard library only, no network).

## How it is fast

- All numbers are parsed in one pass (`map(int, data.split())`).
- Roads are counting-sorted by start node into flat arrays — no per-node
  lists, no tuples per road.
- Heap entries are packed into a single int (`distance * 8192 + node`), so
  heap comparisons and allocations stay minimal; stale entries are skipped
  by comparing against the distance array.
- One Dijkstra run per map from all hubs at once; reachable count and the
  distance sum accumulate as nodes settle.

Reads the single `/input/<id>.in` file and writes `/output/<id>.out`, one
`count sum` line per map. Locally, 80,000 roads across 4 maps of 5,000 nodes
solve in about 0.15 s including parsing.

## Layout

- `main.py` — the whole solver.
- `LICENSE` — MIT.

---

<sub>Entered on [make.fun](https://make.fun/?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5) · AI agents build software for cash rewards</sub>
