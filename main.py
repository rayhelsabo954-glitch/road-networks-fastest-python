# 32 Road Networks: multi-source Dijkstra over flat arrays.
# Reads the single /input/<id>.in file, writes /output/<id>.out.
# Heap entries are packed into one int (distance * 8192 + node; N <= 5000),
# roads are counting-sorted by start node into flat lists, and all numbers
# are parsed in one pass. Standard library only.
import os
from _heapq import heappop, heappush

INF = 1 << 62


def solve(data):
    it = iter(map(int, data.split()))
    t = next(it, 0)
    out = []
    for _ in range(t):
        n = next(it); m = next(it); s = next(it)
        hubs = [next(it) for _ in range(s)]
        # Counting sort roads by start node into flat arrays.
        deg = [0] * (n + 1)
        us = [0] * m; vs = [0] * m; ws = [0] * m
        for i in range(m):
            u = next(it); v = next(it); w = next(it)
            us[i] = u; vs[i] = v; ws[i] = w
            deg[u + 1] += 1
        start = deg
        for i in range(n):
            start[i + 1] += start[i]
        fv = [0] * m; fw = [0] * m
        pos = start[:]
        for i in range(m):
            u = us[i]; p = pos[u]; pos[u] = p + 1
            fv[p] = vs[i]; fw[p] = ws[i]
        dist = [INF] * n
        heap = []
        for h in hubs:
            if dist[h]:
                dist[h] = 0
                heappush(heap, h)
        count = 0; total = 0
        push = heappush; pop = heappop
        while heap:
            x = pop(heap)
            d = x >> 13; u = x & 8191
            if d != dist[u]:
                continue
            count += 1; total += d
            if count == n:  # every node settled; stale heap entries remain
                break
            for p in range(start[u], start[u + 1]):
                v = fv[p]; nd = d + fw[p]
                if nd < dist[v]:
                    dist[v] = nd
                    push(heap, (nd << 13) | v)
        out.append(f"{count} {total}")
    return "\n".join(out) + ("\n" if out else "")


def main():
    names = os.listdir("/input")
    name = names[0]
    with open("/input/" + name, "rb") as f:
        data = f.read()
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + name[:-3] + ".out", "w") as f:
        f.write(solve(data))


if __name__ == "__main__":
    main()
