"""Day 4: binary search（二分查找）。

在有序数组中查找目标值：每次取中间元素比较，
比目标大就往左半边找，比目标小就往右半边找，
直到找到或区间为空。时间复杂度 O(log n)。
"""


def binary_search(sorted_items: list[int], target: int) -> int:
    """Return the index of target in sorted_items, or -1 if absent."""
    left, right = 0, len(sorted_items) - 1
    while left <= right:
        mid = (left + right) // 2
        if sorted_items[mid] == target:
            return mid
        if sorted_items[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def binary_search_leftmost(sorted_items: list[int], target: int) -> int:
    """Return the first index of target, or -1 if absent."""
    left, right = 0, len(sorted_items)
    while left < right:
        mid = (left + right) // 2
        if sorted_items[mid] < target:
            left = mid + 1
        else:
            right = mid
    if left < len(sorted_items) and sorted_items[left] == target:
        return left
    return -1


def main() -> None:
    data = [1, 3, 5, 7, 9, 11, 13]
    for target in (7, 1, 13, 8):
        print(f"{target}: index {binary_search(data, target)}")


if __name__ == "__main__":
    # 自测
    assert binary_search([], 5) == -1
    assert binary_search([5], 5) == 0
    assert binary_search([5], 3) == -1
    assert binary_search([1, 3, 5, 7, 9], 1) == 0
    assert binary_search([1, 3, 5, 7, 9], 9) == 4
    assert binary_search([1, 3, 5, 7, 9], 5) == 2
    assert binary_search([1, 3, 5, 7, 9], 4) == -1
    assert binary_search([1, 3, 5, 7, 9], 0) == -1
    assert binary_search([1, 3, 5, 7, 9], 10) == -1
    assert binary_search_leftmost([1, 2, 2, 2, 3], 2) == 1
    assert binary_search_leftmost([1, 2, 2, 2, 3], 4) == -1
    main()
