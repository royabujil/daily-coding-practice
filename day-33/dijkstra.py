"""Day 33: Dijkstra shortest path (non-negative weights).

Two versions:
- dijkstra: binary-heap Dijkstra returning distances from a source.
- dijkstra_path: same, plus predecessor tracking to rebuild one path.
"""

import heapq
import random


def dijkstra(n, edges, source):
    """edges: list of (u, v, w) undirected, w >= 0. Returns dist list."""
    graph = [[] for _ in range(n)]
    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))
    dist = [float("inf")] * n
    dist[source] = 0
    heap = [(0, source)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        for v, w in graph[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    return dist


def dijkstra_path(n, edges, source, target):
    graph = [[] for _ in range(n)]
    for u, v, w in edges:
        graph[u].append((v, w))
        graph[v].append((u, w))
    dist = [float("inf")] * n
    prev = [-1] * n
    dist[source] = 0
    heap = [(0, source)]
    while heap:
        d, u = heapq.heappop(heap)
        if d > dist[u]:
            continue
        if u == target:
            break
        for v, w in graph[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                prev[v] = u
                heapq.heappush(heap, (nd, v))
    if dist[target] == float("inf"):
        return float("inf"), []
    path = []
    node = target
    while node != -1:
        path.append(node)
        node = prev[node]
    path.reverse()
    return dist[target], path


def bellman_ford(n, edges, source):
    dist = [float("inf")] * n
    dist[source] = 0
    for _ in range(n - 1):
        changed = False
        for u, v, w in edges:
            if dist[u] + w < dist[v]:
                dist[v] = dist[u] + w
                changed = True
            if dist[v] + w < dist[u]:
                dist[u] = dist[v] + w
                changed = True
        if not changed:
            break
    return dist


def selftest():
    # classic example
    edges = [(0, 1, 4), (0, 2, 1), (2, 1, 2), (1, 3, 1), (2, 3, 5)]
    assert dijkstra(4, edges, 0) == [0, 3, 1, 4]
    cost, path = dijkstra_path(4, edges, 0, 3)
    assert cost == 4 and path == [0, 2, 1, 3], (cost, path)
    # unreachable
    assert dijkstra(3, [(0, 1, 1)], 0)[2] == float("inf")
    assert dijkstra_path(3, [(0, 1, 1)], 0, 2) == (float("inf"), [])
    # random comparison vs Bellman-Ford
    rng = random.Random(33)
    for _ in range(300):
        n = rng.randint(1, 12)
        edges = []
        for u in range(n):
            for v in range(u + 1, n):
                if rng.random() < 0.35:
                    edges.append((u, v, rng.randint(0, 20)))
        source = rng.randrange(n)
        assert dijkstra(n, edges, source) == bellman_ford(n, edges, source)
        # path cost matches distance
        target = rng.randrange(n)
        cost, path = dijkstra_path(n, edges, source, target)
        dist = dijkstra(n, edges, source)
        assert cost == dist[target]
        if path:
            assert path[0] == source and path[-1] == target
    print("SELFTEST_OK")


if __name__ == "__main__":
    selftest()
