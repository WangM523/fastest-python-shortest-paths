import os
from _heapq import heappop, heappush, heapify
from itertools import islice

INF = 1 << 62


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = ""
    for entry in os.listdir(in_dir):
        if entry.endswith(".in"):
            name = entry
            break
    with open(os.path.join(in_dir, name), "rb") as f:
        data = list(map(int, f.read().split()))

    pop = heappop
    push = heappush
    answers = []
    it = iter(data)
    for _ in range(next(it)):
        n = next(it)
        m = next(it)
        s = next(it)
        hubs = list(islice(it, s))
        if m == 0 or s == n:
            # No roads, or every node is a hub at distance 0: skip the roads.
            next(islice(it, 3 * m, 3 * m), None)
            answers.append(f"{s if m == 0 else n} 0")
            continue

        adj = [[] for _ in range(n)]
        seg = islice(it, 3 * m)
        if 2 * m > 3 * n * n:
            # Dense map: many parallel roads. Keep only the shortest road
            # between each pair (matrix), so Dijkstra relaxes far fewer edges.
            mat = [[INF] * n for _ in range(n)]
            for u, v, w in zip(seg, seg, seg):
                row = mat[u]
                if w < row[v]:
                    row[v] = w
            for u, row in enumerate(mat):
                adj[u] = [(v, w) for v, w in enumerate(row) if w != INF]
        else:
            for u, v, w in zip(seg, seg, seg):
                adj[u].append((v, w))

        # Multi-source Dijkstra. Heap entries pack (distance, node) into one
        # int: distance << 13 | node (n <= 5000 < 8192).
        dist = [INF] * n
        heap = []
        for h in hubs:
            dist[h] = 0
            heap.append(h)
        heapify(heap)
        count = 0
        total = 0
        while heap:
            x = pop(heap)
            u = x & 8191
            d = x >> 13
            if d != dist[u]:
                continue
            count += 1
            total += d
            if count == n:
                break
            for v, w in adj[u]:
                nd = d + w
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        answers.append(f"{count} {total}")

    with open(os.path.join(out_dir, name[:-3] + ".out"), "w") as f:
        f.write("\n".join(answers) + "\n")


main()
