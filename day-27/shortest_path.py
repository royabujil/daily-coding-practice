"""Day 27: 图——无权图最短路径（BFS）。

给定无向无权图（邻接表表示，节点为整数），求从起点到终点的
最短路径长度（边数），不可达返回 -1。

核心想法：无权图里 BFS 按层推进，第一次碰到终点时的层数
就是最短距离——因为队列保证先处理距离小的节点。
附带返回具体路径的版本：记录每个节点的前驱，终点回溯到起点。
"""

from collections import deque


def shortest_path_length(graph: dict[int, list[int]], start: int, goal: int) -> int:
    """BFS 按层推进求最短边数。时间 O(V + E)。"""
    if start == goal:
        return 0
    visited = {start}
    queue: deque[tuple[int, int]] = deque([(start, 0)])
    while queue:
        node, dist = queue.popleft()
        for nxt in graph.get(node, []):
            if nxt == goal:
                return dist + 1
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, dist + 1))
    return -1


def shortest_path(graph: dict[int, list[int]], start: int, goal: int) -> list[int]:
    """进阶：记录前驱，回溯出一条最短路径；不可达返回空列表。"""
    if start == goal:
        return [start]
    prev: dict[int, int] = {start: -1}
    queue: deque[int] = deque([start])
    while queue:
        node = queue.popleft()
        for nxt in graph.get(node, []):
            if nxt not in prev:
                prev[nxt] = node
                if nxt == goal:
                    path = [goal]
                    while path[-1] != start:
                        path.append(prev[path[-1]])
                    return path[::-1]
                queue.append(nxt)
    return []


if __name__ == "__main__":
    import random

    graph = {0: [1, 2], 1: [0, 3], 2: [0, 3], 3: [1, 2, 4], 4: [3]}
    assert shortest_path_length(graph, 0, 4) == 3
    assert shortest_path(graph, 0, 4) in ([0, 1, 3, 4], [0, 2, 3, 4])
    assert shortest_path_length(graph, 0, 0) == 0
    assert shortest_path_length({0: [1], 1: [0], 2: []}, 0, 2) == -1
    assert shortest_path({0: [1], 1: [0], 2: []}, 0, 2) == []

    rng = random.Random(20261227)
    for _ in range(300):
        n = rng.randint(1, 10)
        g: dict[int, list[int]] = {i: [] for i in range(n)}
        for i in range(n):
            for j in range(i + 1, n):
                if rng.random() < 0.35:
                    g[i].append(j)
                    g[j].append(i)
        start, goal = rng.randrange(n), rng.randrange(n)
        # 朴素对照：反复松弛所有边（Bellman 式）求最短距离
        dist = {start: 0}
        changed = True
        while changed:
            changed = False
            for u, neighbours in g.items():
                if u in dist:
                    for v in neighbours:
                        if v not in dist or dist[v] > dist[u] + 1:
                            dist[v] = dist[u] + 1
                            changed = True
        expected = dist.get(goal, -1)
        assert shortest_path_length(g, start, goal) == expected, (g, start, goal)
        path = shortest_path(g, start, goal)
        if expected == -1:
            assert path == []
        else:
            assert len(path) - 1 == expected
            assert path[0] == start and path[-1] == goal
            for a, b in zip(path, path[1:]):
                assert b in g[a]
    print("SELFTEST_OK")
