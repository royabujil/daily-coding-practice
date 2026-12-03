"""Day 3: sorting（排序）——归并排序。

归并排序：分治法。把数组不断对半分，直到每份只剩一个元素（天然有序），
再把相邻的有序份两两合并，最终得到有序数组。时间复杂度 O(n log n)，
空间复杂度 O(n)，是稳定的排序算法。
"""


def merge_sort(items: list[int]) -> list[int]:
    """Return a new list with the items in ascending order (merge sort)."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left = merge_sort(items[:mid])
    right = merge_sort(items[mid:])
    return _merge(left, right)


def _merge(left: list[int], right: list[int]) -> list[int]:
    merged: list[int] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            merged.append(left[i])
            i += 1
        else:
            merged.append(right[j])
            j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def main() -> None:
    data = [38, 27, 43, 3, 9, 82, 10]
    print("before:", data)
    print("after: ", merge_sort(data))


if __name__ == "__main__":
    # 自测
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]
    assert merge_sort([3, 1, 2]) == [1, 2, 3]
    assert merge_sort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert merge_sort([38, 27, 43, 3, 9, 82, 10]) == [3, 9, 10, 27, 38, 43, 82]
    assert merge_sort([2, 2, 1, 3, 3]) == [1, 2, 2, 3, 3]
    assert merge_sort([-5, 0, -1, 3]) == [-5, -1, 0, 3]
    assert merge_sort([1, 2, 3]) == [1, 2, 3]
    main()
