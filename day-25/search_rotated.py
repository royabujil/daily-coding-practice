"""Day 25: 二分查找进阶——搜索旋转排序数组。

数组原本严格升序，整体向右轮转了未知步数（可能为 0），
元素互不相同。给定 target，返回它的下标，不存在返回 -1，
要求 O(log n)。

核心想法：旋转后数组由两段升序拼成。取中点 mid，先判断哪一半
是有序的（nums[lo] <= nums[mid] 则左半有序，否则右半有序），
再看 target 是否落在有序那一半的取值范围内，决定往哪边收缩。
附带先找旋转点再二分的版本，把问题拆成两步。
"""


def search(nums: list[int], target: int) -> int:
    """一遍二分：先判有序半边，再决定收缩方向。时间 O(log n)。"""
    lo, hi = 0, len(nums) - 1
    while lo <= hi:
        mid = (lo + hi) // 2
        if nums[mid] == target:
            return mid
        if nums[lo] <= nums[mid]:  # 左半 [lo, mid] 有序
            if nums[lo] <= target < nums[mid]:
                hi = mid - 1
            else:
                lo = mid + 1
        else:  # 右半 [mid, hi] 有序
            if nums[mid] < target <= nums[hi]:
                lo = mid + 1
            else:
                hi = mid - 1
    return -1


def search_via_pivot(nums: list[int], target: int) -> int:
    """进阶拆解版：先二分找最小元素（旋转点），再在对应段二分。"""
    n = len(nums)
    if n == 0:
        return -1
    lo, hi = 0, n - 1
    while lo < hi:
        mid = (lo + hi) // 2
        if nums[mid] > nums[hi]:
            lo = mid + 1
        else:
            hi = mid
    pivot = lo

    def bisect(left: int, right: int) -> int:
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return -1

    found = bisect(0, pivot - 1)
    return found if found != -1 else bisect(pivot, n - 1)


if __name__ == "__main__":
    import random

    assert search([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert search([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert search([1], 0) == -1
    assert search([], 5) == -1
    assert search([1, 3], 3) == 1
    assert search_via_pivot([4, 5, 6, 7, 0, 1, 2], 2) == 6

    rng = random.Random(20261225)
    for _ in range(300):
        n = rng.randint(0, 15)
        base = sorted(rng.sample(range(-100, 101), n)) if n else []
        shift = rng.randint(0, n - 1) if n else 0
        nums = base[-shift:] + base[:-shift] if shift else list(base)
        target = rng.randint(-110, 110)
        expected = nums.index(target) if target in nums else -1
        assert search(nums, target) == expected, (nums, target)
        assert search_via_pivot(nums, target) == expected, (nums, target)
    print("SELFTEST_OK")
