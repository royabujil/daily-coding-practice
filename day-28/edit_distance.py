"""Day 28: 动态规划——编辑距离。

给定两个字符串 word1 与 word2，可以对 word1 做三种操作：
插入一个字符、删除一个字符、替换一个字符（各计 1 步）。
求把 word1 变成 word2 的最少步数。

核心想法：dp[i][j] 表示 word1 前 i 个字符变成 word2 前 j 个字符
的最少步数。末尾字符相同则 dp[i][j] = dp[i-1][j-1]；不同则在
删除（dp[i-1][j]）、插入（dp[i][j-1]）、替换（dp[i-1][j-1]）
三者里取最小再加 1。附带只保留一行的空间优化版本。
"""


def min_distance(word1: str, word2: str) -> int:
    """二维 DP 填表。时间 O(mn)，空间 O(mn)。"""
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i  # 全部删除
    for j in range(n + 1):
        dp[0][j] = j  # 全部插入
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i - 1] == word2[j - 1]:
                dp[i][j] = dp[i - 1][j - 1]
            else:
                dp[i][j] = 1 + min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1])
    return dp[m][n]


def min_distance_1d(word1: str, word2: str) -> int:
    """空间优化：只保留一行，左上角的值用变量暂存。空间 O(n)。"""
    m, n = len(word1), len(word2)
    dp = list(range(n + 1))
    for i in range(1, m + 1):
        prev_diag = dp[0]
        dp[0] = i
        for j in range(1, n + 1):
            old = dp[j]
            if word1[i - 1] == word2[j - 1]:
                dp[j] = prev_diag
            else:
                dp[j] = 1 + min(dp[j], dp[j - 1], prev_diag)
            prev_diag = old
    return dp[n]


def _brute(word1: str, word2: str) -> int:
    """记忆化递归对照：直接按操作定义展开。"""
    from functools import lru_cache

    @lru_cache(maxsize=None)
    def solve(i: int, j: int) -> int:
        if i == 0:
            return j
        if j == 0:
            return i
        if word1[i - 1] == word2[j - 1]:
            return solve(i - 1, j - 1)
        return 1 + min(solve(i - 1, j), solve(i, j - 1), solve(i - 1, j - 1))

    return solve(len(word1), len(word2))


if __name__ == "__main__":
    import random

    assert min_distance("horse", "ros") == 3
    assert min_distance("intention", "execution") == 5
    assert min_distance("", "") == 0
    assert min_distance("abc", "") == 3
    assert min_distance("", "abc") == 3
    assert min_distance("same", "same") == 0
    assert min_distance_1d("horse", "ros") == 3

    rng = random.Random(20261228)
    for _ in range(300):
        a = "".join(rng.choice("abc") for _ in range(rng.randint(0, 7)))
        b = "".join(rng.choice("abc") for _ in range(rng.randint(0, 7)))
        expected = _brute(a, b)
        assert min_distance(a, b) == expected, (a, b)
        assert min_distance_1d(a, b) == expected, (a, b)
    print("SELFTEST_OK")
