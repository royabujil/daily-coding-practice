"""Day 23: 数组——轮转数组。

给定数组 nums 和非负整数 k，把数组向右轮转 k 步（最后 k 个元素
依次移到最前面），原地完成。k 可以大于数组长度，实际轮转 k % n 步。

核心想法（三段反转）：向右轮转 k 步等价于把数组切成两段交换顺序。
先整体反转，再分别反转前 k 个和后 n-k 个，每段内部的相对顺序
就恢复了。附带切片版本：用拼接直接写出结果，简单但需要额外空间。
"""


def rotate(nums: list[int], k: int) -> None:
    """三段反转原地轮转。时间 O(n)，空间 O(1)。"""
    n = len(nums)
    if n == 0:
        return
    k %= n
    if k == 0:
        return

    def reverse(lo: int, hi: int) -> None:
        while lo < hi:
            nums[lo], nums[hi] = nums[hi], nums[lo]
            lo += 1
            hi -= 1

    reverse(0, n - 1)
    reverse(0, k - 1)
    reverse(k, n - 1)


def rotated(nums: list[int], k: int) -> list[int]:
    """切片版本：返回轮转后的新列表，不改动输入。空间 O(n)。"""
    n = len(nums)
    if n == 0:
        return []
    k %= n
    if k == 0:
        return list(nums)
    return nums[-k:] + nums[:-k]


if __name__ == "__main__":
    import random

    a = [1, 2, 3, 4, 5, 6, 7]
    rotate(a, 3)
    assert a == [5, 6, 7, 1, 2, 3, 4]
    b = [-1, -100, 3, 99]
    rotate(b, 2)
    assert b == [3, 99, -1, -100]
    c = [1, 2]
    rotate(c, 3)  # k 大于长度，按 k % n
    assert c == [2, 1]
    d = []
    rotate(d, 5)
    assert d == []
    e = [42]
    rotate(e, 100)
    assert e == [42]

    rng = random.Random(20261223)
    for _ in range(300):
        n = rng.randint(0, 12)
        nums = [rng.randint(-50, 50) for _ in range(n)]
        k = rng.randint(0, 30)
        expected = rotated(nums, k)
        work = list(nums)
        rotate(work, k)
        assert work == expected, (nums, k)
        # 与逐步轮转的朴素定义对照
        naive = list(nums)
        for _ in range(k % n if n else 0):
            naive = [naive[-1]] + naive[:-1]
        assert work == naive, (nums, k)
    print("SELFTEST_OK")
