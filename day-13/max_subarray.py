"""Day 13: 动态规划入门（Kadane 算法）——最大子数组和。

给定一个整数数组，找出和最大的连续子数组，返回它的和。
核心想法：以当前位置结尾的最优解，要么是「把前一段最优解接上当前数」，
要么是「从当前数重新开始」。一次遍历即可，时间复杂度 O(n)，空间 O(1)。
"""

from __future__ import annotations


def max_subarray(nums: list[int]) -> int:
    """返回 nums 中连续子数组的最大和（子数组至少含一个元素）。

    cur 表示「以当前元素结尾的子数组」能取得的最大和：
    若 cur 已经为负，接上当前数只会更差，不如从当前数重新开始。
    best 记录遍历过程中见过的最大 cur。
    """
    if not nums:
        raise ValueError("nums must not be empty")
    cur = best = nums[0]
    for x in nums[1:]:
        cur = max(x, cur + x)
        best = max(best, cur)
    return best


def max_subarray_range(nums: list[int]) -> tuple[int, int, int]:
    """返回 (最大和, 起始下标, 结束下标)，下标含两端；并列时取最先出现的一段。"""
    if not nums:
        raise ValueError("nums must not be empty")
    cur = best = nums[0]
    cur_start = 0
    best_start = best_end = 0
    for i, x in enumerate(nums[1:], start=1):
        if cur < 0:
            cur = x
            cur_start = i
        else:
            cur += x
        if cur > best:
            best = cur
            best_start, best_end = cur_start, i
    return best, best_start, best_end


if __name__ == "__main__":
    # 经典例子
    assert max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6  # [4, -1, 2, 1]
    assert max_subarray([1]) == 1
    assert max_subarray([5, 4, -1, 7, 8]) == 23
    # 全是负数：取最大的那个单元素
    assert max_subarray([-3, -1, -2]) == -1
    assert max_subarray([-5]) == -5
    # 全是正数：整段相加
    assert max_subarray([1, 2, 3]) == 6
    # 中间有负数但接上仍划算
    assert max_subarray([2, -1, 2]) == 3
    # 返回区间
    assert max_subarray_range([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == (6, 3, 6)
    assert max_subarray_range([-3, -1, -2]) == (-1, 1, 1)
    assert max_subarray_range([1, 2, 3]) == (6, 0, 2)
    # 空数组应报错
    try:
        max_subarray([])
    except ValueError:
        pass
    else:
        raise AssertionError("empty list should raise ValueError")

    # 与暴力解对照：枚举所有子数组
    import random

    def brute(nums: list[int]) -> int:
        return max(sum(nums[i : j + 1]) for i in range(len(nums)) for j in range(i, len(nums)))

    rng = random.Random(13)
    for _ in range(300):
        nums = [rng.randint(-9, 9) for _ in range(rng.randint(1, 14))]
        assert max_subarray(nums) == brute(nums), nums
        total, lo, hi = max_subarray_range(nums)
        assert total == brute(nums) and sum(nums[lo : hi + 1]) == total, nums
    print("SELFTEST_OK")
