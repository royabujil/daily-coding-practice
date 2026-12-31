"""Day 31: 动态规划进阶——最长递增子序列。

给定整数数组 nums，求最长严格递增子序列的长度。
子序列保持原相对顺序，可以不连续。

核心想法：dp[i] 表示以 nums[i] 结尾的最长递增子序列长度，
对每个 i 回看所有 j < i，nums[j] < nums[i] 时 dp[i] 可以接在
dp[j] 后面，取最大值加一。O(n^2)。附带贪心加二分的 O(n log n)
版本：维护「长度为 L 的递增子序列的最小可能结尾」数组，
这个数组本身递增，每个新元素用二分找到它能接上的位置。
"""

from bisect import bisect_left


def length_of_lis(nums: list[int]) -> int:
    """DP 版：dp[i] 是以 nums[i] 结尾的最长长度。时间 O(n^2)。"""
    if not nums:
        return 0
    dp = [1] * len(nums)
    best = 1
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
        best = max(best, dp[i])
    return best


def length_of_lis_fast(nums: list[int]) -> int:
    """贪心 + 二分版：tails[L] 是长度 L+1 的子序列的最小结尾。O(n log n)。"""
    tails: list[int] = []
    for x in nums:
        idx = bisect_left(tails, x)
        if idx == len(tails):
            tails.append(x)
        else:
            tails[idx] = x
    return len(tails)


def _brute(nums: list[int]) -> int:
    """暴力对照：枚举全部子序列取最长递增者（只适合小 n）。"""
    best = 0
    n = len(nums)
    for mask in range(1 << n):
        seq = [nums[i] for i in range(n) if mask >> i & 1]
        if all(seq[i] < seq[i + 1] for i in range(len(seq) - 1)):
            best = max(best, len(seq))
    return best


if __name__ == "__main__":
    import random

    assert length_of_lis([10, 9, 2, 5, 3, 7, 101, 18]) == 4
    assert length_of_lis([0, 1, 0, 3, 2, 3]) == 4
    assert length_of_lis([7, 7, 7, 7]) == 1  # 严格递增，相等不算
    assert length_of_lis([]) == 0
    assert length_of_lis_fast([10, 9, 2, 5, 3, 7, 101, 18]) == 4

    rng = random.Random(20261231)
    for _ in range(300):
        n = rng.randint(0, 10)
        nums = [rng.randint(0, 12) for _ in range(n)]
        expected = _brute(nums)
        assert length_of_lis(nums) == expected, nums
        assert length_of_lis_fast(nums) == expected, nums
    print("SELFTEST_OK")
