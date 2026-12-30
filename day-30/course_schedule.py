"""Day 30: 图——课程表（拓扑排序判环）。

共有 num_courses 门课，编号 0 到 num_courses-1。先修关系
prerequisites[i] = [a, b] 表示学 a 之前必须先学 b。
判断能否学完全部课程（即先修关系里没有环）。

核心想法（Kahn 算法）：统计每门课的入度（还差几门先修课），
入度为 0 的课先学，学完就把它的后继入度减一、减到 0 就入队。
最后学完的课程数等于总数，说明无环。附带返回一种合法学习
顺序的版本，以及 DFS 三色标记判环的对照版本。
"""

from collections import deque


def can_finish(num_courses: int, prerequisites: list[list[int]]) -> bool:
    """Kahn 算法：入度归零逐个出队。时间 O(V + E)。"""
    return len(find_order(num_courses, prerequisites)) == num_courses


def find_order(num_courses: int, prerequisites: list[list[int]]) -> list[int]:
    """进阶：返回一种合法学习顺序；有环时返回空列表。"""
    graph: list[list[int]] = [[] for _ in range(num_courses)]
    indegree = [0] * num_courses
    for course, prereq in prerequisites:
        graph[prereq].append(course)
        indegree[course] += 1
    queue = deque(c for c in range(num_courses) if indegree[c] == 0)
    order: list[int] = []
    while queue:
        course = queue.popleft()
        order.append(course)
        for nxt in graph[course]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    return order if len(order) == num_courses else []


def can_finish_dfs(num_courses: int, prerequisites: list[list[int]]) -> bool:
    """对照版本：DFS 三色标记，走到灰色节点即发现环。"""
    graph: list[list[int]] = [[] for _ in range(num_courses)]
    for course, prereq in prerequisites:
        graph[prereq].append(course)
    state = [0] * num_courses  # 0 未访，1 正在访，2 已访完

    def dfs(node: int) -> bool:
        state[node] = 1
        for nxt in graph[node]:
            if state[nxt] == 1:
                return False
            if state[nxt] == 0 and not dfs(nxt):
                return False
        state[node] = 2
        return True

    return all(state[c] != 0 or dfs(c) for c in range(num_courses))


if __name__ == "__main__":
    import random

    assert can_finish(2, [[1, 0]])
    assert not can_finish(2, [[1, 0], [0, 1]])
    assert can_finish(1, [])
    order = find_order(4, [[1, 0], [2, 0], [3, 1], [3, 2]])
    assert order[0] == 0 and order[-1] == 3 and len(order) == 4
    assert find_order(2, [[1, 0], [0, 1]]) == []

    rng = random.Random(20261230)
    for _ in range(300):
        n = rng.randint(1, 9)
        pairs = [[a, b] for a in range(n) for b in range(n) if a != b and rng.random() < 0.2]
        expected = can_finish_dfs(n, pairs)
        assert can_finish(n, pairs) == expected, (n, pairs)
        order = find_order(n, pairs)
        if not expected:
            assert order == []
        else:
            assert sorted(order) == list(range(n))
            position = {c: i for i, c in enumerate(order)}
            for course, prereq in pairs:
                assert position[prereq] < position[course], (n, pairs, order)
    print("SELFTEST_OK")
