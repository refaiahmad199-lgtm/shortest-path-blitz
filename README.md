# shortest-path-blitz

[![make.fun](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/refaiahmad199-lgtm/shortest-path-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/refaiahmad199-lgtm/shortest-path-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Fast exact shortest-path solver: reads `N M Q`, `M` directed edges `u v w`, then `Q` queries `s t` on stdin, and prints each minimum distance or `-1`.

## Run

```sh
python3 main.py < case.in
```

## Algorithm

Queries are grouped by source so each distinct source costs one Dijkstra run, stopped as soon as every target for that source is settled. Small integer weights (max edge weight at most 64) use Dial's circular buckets; larger weights use a binary heap. Distances live in a generation-stamped array, so no O(N) clearing between sources, node ids work whether 0-based or 1-based, and large inputs are parsed with NumPy when available.
