"""Day 14: 动态规划——爬楼梯。

假设你正在爬楼梯，需要 n 阶才能到达楼顶。每次可以爬 1 或 2 个台阶，
有多少种不同的方法可以爬到楼顶？

核心想法：到达第 n 阶的最后一步，要么是从第 n-1 阶爬 1 阶，
要么是从第 n-2 阶爬 2 阶，所以 ways(n) = ways(n-1) + ways(n-2)。
这正是斐波那契数列：从小到大递推即可，时间 O(n)、空间 O(1)。
附带一个矩阵快速幂版本，把时间降到 O(log n)。
"""

from __future__ import annotations


def climb_stairs(n: int) -> int:
    """返回爬到第 n 阶的方法数（n >= 0；n=0 表示站在原地，算 1 种）。"""
    if n < 0:
        raise ValueError("n must not be negative")
    a, b = 1, 1  # ways(0), ways(1)
    for _ in range(n):
        a, b = b, a + b
    return a


def climb_stairs_fast(n: int) -> int:
    """矩阵快速幂版本：[[1,1],[1,0]]^n 的左上角即 ways(n)，时间 O(log n)。"""
    if n < 0:
        raise ValueError("n must not be negative")

    def mul(x: tuple[int, int, int, int], y: tuple[int, int, int, int]) -> tuple[int, int, int, int]:
        a, b, c, d = x
        e, f, g, h = y
        return (a * e + b * g, a * f + b * h, c * e + d * g, c * f + d * h)

    result = (1, 0, 0, 1)  # 单位矩阵
    base = (1, 1, 1, 0)
    k = n
    while k:
        if k & 1:
            result = mul(result, base)
        base = mul(base, base)
        k >>= 1
    return result[0]


if __name__ == "__main__":
    # 经典例子
    assert climb_stairs(0) == 1
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2  # 1+1, 2
    assert climb_stairs(3) == 3  # 1+1+1, 1+2, 2+1
    assert climb_stairs(4) == 5
    assert climb_stairs(5) == 8
    assert climb_stairs(10) == 89
    # 负数应报错
    for fn in (climb_stairs, climb_stairs_fast):
        try:
            fn(-1)
        except ValueError:
            pass
        else:
            raise AssertionError("negative n should raise ValueError")

    # 与暴力递归对照：直接按定义枚举最后一步（只适合小 n）
    def brute(n: int) -> int:
        if n <= 1:
            return 1
        return brute(n - 1) + brute(n - 2)

    for n in range(0, 21):
        assert climb_stairs(n) == brute(n), n
        assert climb_stairs_fast(n) == brute(n), n
    # 大 n：两个版本互相印证
    for n in (50, 100, 500, 1000):
        assert climb_stairs(n) == climb_stairs_fast(n), n
    print("SELFTEST_OK")
