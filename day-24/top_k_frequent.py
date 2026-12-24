"""Day 24: 哈希与堆——前 K 个高频元素。

给定整数数组 nums 和整数 k，返回出现频率最高的 k 个元素
（顺序任意）。题目保证答案唯一：不存在频率并列跨过第 k 名的情况。

核心想法：先用字典数频率，再用大小为 k 的最小堆挑出前 k 名——
堆顶始终是当前入选者里频率最低的那个，新元素频率更高才换进来。
附带桶排序版本：频率最大不超过 n，按频率分桶后从高往低取，
省掉堆的 log 因子。
"""

from __future__ import annotations

import heapq
from collections import Counter


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    """计数 + 大小为 k 的最小堆。时间 O(n log k)，空间 O(n)。"""
    counts = Counter(nums)
    heap: list[tuple[int, int]] = []
    for value, freq in counts.items():
        heapq.heappush(heap, (freq, value))
        if len(heap) > k:
            heapq.heappop(heap)
    return [value for _, value in heap]


def top_k_frequent_bucket(nums: list[int], k: int) -> list[int]:
    """桶排序版本：按频率分桶，从最高频往下取。时间 O(n)。"""
    counts = Counter(nums)
    buckets: list[list[int]] = [[] for _ in range(len(nums) + 1)]
    for value, freq in counts.items():
        buckets[freq].append(value)
    result: list[int] = []
    for freq in range(len(nums), 0, -1):
        for value in buckets[freq]:
            result.append(value)
            if len(result) == k:
                return result
    return result


if __name__ == "__main__":
    import random

    assert sorted(top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == [1, 2]
    assert top_k_frequent([1], 1) == [1]
    assert sorted(top_k_frequent_bucket([4, 4, 5, 5, 5, 6], 2)) == [4, 5]

    rng = random.Random(20261224)
    checked = 0
    for _ in range(600):
        # 构造频率互不相同的数组，保证前 k 名唯一
        distinct = rng.randint(1, 8)
        values = rng.sample(range(-20, 21), distinct)
        freqs = rng.sample(range(1, 30), distinct)
        nums: list[int] = []
        for v, f in zip(values, freqs):
            nums.extend([v] * f)
        rng.shuffle(nums)
        k = rng.randint(1, distinct)
        expected = sorted(values, key=lambda v: freqs[values.index(v)], reverse=True)[:k]
        assert sorted(top_k_frequent(nums, k)) == sorted(expected), (nums, k)
        assert sorted(top_k_frequent_bucket(nums, k)) == sorted(expected), (nums, k)
        checked += 1
    assert checked == 600
    print("SELFTEST_OK")
