"""Day 11: 哈希表（hash table）——两数之和。

给定一个整数数组和一个目标值，找出数组中和为目标值的两个数的下标。
用字典记录「数值 -> 下标」，一次遍历即可完成，时间复杂度 O(n)。
"""

from __future__ import annotations


def two_sum(nums: list[int], target: int) -> list[int]:
    """返回和为 target 的两个数的下标。

    遍历数组时，把已经看过的数存进字典；对当前数 x，只需看
    target - x 是否已经在字典里出现过，是就直接返回下标对。

    题目保证恰好有一组解；无解时返回空列表。
    """
    seen: dict[int, int] = {}
    for i, x in enumerate(nums):
        need = target - x
        if need in seen:
            return [seen[need], i]
        seen[x] = i
    return []


def two_sum_all_pairs(nums: list[int], target: int) -> list[tuple[int, int]]:
    """返回所有和为 target 的不重复数值对（按数值去重，不计下标）。

    同样用字典记录出现过的数值，但不提前返回，而是收集全部配对；
    用集合去重，保证 (a, b) 与 (b, a) 只出现一次，且 a <= b。
    """
    seen: set[int] = set()
    pairs: set[tuple[int, int]] = set()
    for x in nums:
        need = target - x
        if need in seen:
            pairs.add((min(x, need), max(x, need)))
        seen.add(x)
    return sorted(pairs)


if __name__ == "__main__":
    # 经典例子
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    # 答案在数组尾部
    assert two_sum([3, 2, 4], 6) == [1, 2]
    # 两个相同数配对
    assert two_sum([3, 3], 6) == [0, 1]
    # 含负数
    assert two_sum([-1, -2, -3, -4, -5], -8) == [2, 4]
    # 无解
    assert two_sum([1, 2, 3], 10) == []
    # 空数组
    assert two_sum([], 0) == []
    # 全部数值对：去重且不计顺序
    assert two_sum_all_pairs([2, 7, 11, 15, 7, 2], 9) == [(2, 7)]
    assert two_sum_all_pairs([1, 2, 3, 4, 5], 6) == [(1, 5), (2, 4)]
    assert two_sum_all_pairs([1, 2, 3], 10) == []
    print("SELFTEST_OK")
