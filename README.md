# Fastest Python Shortest Paths (32 Road Networks)

[![make.fun · u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![rank](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/WangM523/fastest-python-shortest-paths/rank.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)
[![reward](https://make.fun/badge/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5/WangM523/fastest-python-shortest-paths/reward.svg)](https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5)

Entry for the make.fun bounty "32 Road Networks: Fastest Python Shortest
Paths": https://make.fun/bounty/u-bryanphan-32-road-networks-fastest-python-shortest-38e299b5

`main.py` (Python 3.13, standard library only) reads the single file in
`/input` (or `$MAKEFUN_INPUT_DIR`) and writes one line per map to
`/output/<id>.out` (or `$MAKEFUN_OUTPUT_DIR`): the number of nodes reachable
from any hub and the sum of their shortest distances.

## How it is fast

- All numbers are parsed in one C-speed pass: `list(map(int, data.split()))`,
  then consumed through an iterator, so edge triples come from
  `zip(seg, seg, seg)` over an `islice` with no index arithmetic.
- One multi-source Dijkstra per map (all hubs seeded at distance 0), not one
  run per hub. Heap entries pack `(distance, node)` into a single int
  (`distance << 13 | node`), and the heap comes from the C `_heapq` module
  directly, skipping the Python `heapq` module's compile time.
- Adjacency is a list of `(node, weight)` tuples; stale heap entries are
  skipped by comparing against the settled distance, and the search stops
  as soon as every node is settled.
- Dense maps (more than 1.5 roads per node pair) first collapse parallel
  roads through a matrix, keeping only the shortest road between each pair,
  so Dijkstra relaxes far fewer edges.
- Maps with no roads, or where every node is a hub, are answered directly.
