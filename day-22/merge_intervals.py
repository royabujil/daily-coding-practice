"""Day 22: 排序与扫描——合并区间。

给定一组区间 [start, end]，把所有重叠（或首尾相接）的区间合并，
返回互不重叠、按起点升序排列的结果。输入顺序任意，可以为空。

核心想法：先按起点排序，再从左到右扫描。维护当前正在合并的区间：
下一个区间的起点落在当前区间内（或恰好接上），就把当前区间的
右端扩到两者右端的最大值；否则当前区间定稿，开始新的一段。
排序是关键——排好之后只需要和「最后一段」比较，不用两两比。
附带进阶版本：把一个新区间插入已合并好的有序区间列表，
只扫一遍完成插入与合并。
"""

from __future__ import annotations


def merge(intervals: list[list[int]]) -> list[list[int]]:
    """排序后扫描合并：重叠或相接的区间并成一段。

    时间 O(n log n)（排序主导），空间 O(n)。不改动输入。
    """
    if not intervals:
        return []
    ordered = sorted((list(iv) for iv in intervals), key=lambda iv: iv[0])
    merged: list[list[int]] = [ordered[0]]
    for start, end in ordered[1:]:
        last = merged[-1]
        if start <= last[1]:  # 重叠或相接，扩右端
            last[1] = max(last[1], end)
        else:
            merged.append([start, end])
    return merged


def insert_interval(intervals: list[list[int]], new_interval: list[int]) -> list[list[int]]:
    """进阶：把 new_interval 插入已合并、按起点升序的 intervals。

    一遍扫描分三段：完全在新区间左边的原样保留，与新区间重叠的
    逐个吸收（扩左右端），完全在右边的原样保留。
    """
    start, end = new_interval
    result: list[list[int]] = []
    i, n = 0, len(intervals)
    while i < n and intervals[i][1] < start:  # 完全在左边
        result.append(list(intervals[i]))
        i += 1
    while i < n and intervals[i][0] <= end:  # 与新区间重叠，吸收
        start = min(start, intervals[i][0])
        end = max(end, intervals[i][1])
        i += 1
    result.append([start, end])
    while i < n:  # 完全在右边
        result.append(list(intervals[i]))
        i += 1
    return result


def _brute_merge(intervals: list[list[int]]) -> list[list[int]]:
    """暴力对照（整数端点）：把覆盖到的单位段 [x, x+1) 全部标出再拼回区间。

    相接的区间共享端点，单位段拼回时自然连成一段，与主版本的
    「相接也合并」口径一致。
    """
    covered: set[int] = set()
    points: set[int] = set()
    for start, end in intervals:
        points.add(start)
        points.add(end)
        covered.update(range(start, end))
    result: list[list[int]] = []
    for x in sorted(covered):
        if result and result[-1][1] == x:
            result[-1][1] = x + 1
        else:
            result.append([x, x + 1])
    # 零宽区间 [x, x] 不覆盖单位段，单独补回（若未被已有段吞掉）
    for x in sorted(points):
        if all(not (s <= x <= e) for s, e in result) and any(s == x == e for s, e in intervals):
            result.append([x, x])
    result.sort(key=lambda iv: iv[0])
    return result


if __name__ == "__main__":
    import random

    # 经典例子
    assert merge([[1, 3], [2, 6], [8, 10], [15, 18]]) == [[1, 6], [8, 10], [15, 18]]
    assert merge([[1, 4], [4, 5]]) == [[1, 5]]  # 相接也合并
    assert merge([[1, 4], [2, 3]]) == [[1, 4]]  # 完全嵌套
    assert merge([]) == []
    assert merge([[5, 5]]) == [[5, 5]]
    assert merge([[8, 10], [1, 3], [2, 6]]) == [[1, 6], [8, 10]]  # 输入乱序
    original = [[1, 3], [2, 6]]
    merge(original)
    assert original == [[1, 3], [2, 6]]  # 不改动输入
    assert insert_interval([[1, 3], [6, 9]], [2, 5]) == [[1, 5], [6, 9]]
    assert insert_interval([[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]) == [[1, 2], [3, 10], [12, 16]]

    # 随机对照：整数端点的小区间组，与单位段暴力解比对；
    # 进阶版插入结果要与「把新区间加进去整体合并」一致
    rng = random.Random(20261222)
    for _ in range(300):
        intervals = []
        for _ in range(rng.randint(0, 8)):
            a = rng.randint(0, 20)
            b = a + rng.randint(0, 8)
            intervals.append([a, b])
        assert merge(intervals) == _brute_merge(intervals), intervals
        new_a = rng.randint(0, 20)
        new_interval = [new_a, new_a + rng.randint(0, 8)]
        assert insert_interval(merge(intervals), new_interval) == merge(intervals + [new_interval]), (
            intervals,
            new_interval,
        )
    print("SELFTEST_OK")
