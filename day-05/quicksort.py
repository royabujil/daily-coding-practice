"""Day 5: 快速排序（quicksort）。

分治排序：选一个基准（pivot），把小于基准的放左边、大于基准的放右边，
再对左右两边递归排序。平均时间复杂度 O(n log n)，原地排序只需 O(log n) 栈空间。
基准随机选，避免有序输入退化成 O(n^2)。
"""

import random


def _partition(items: list[int], low: int, high: int) -> int:
    """Lomuto 分区：以 items[high] 为基准，返回基准最终下标。"""
    pivot = items[high]
    i = low
    for j in range(low, high):
        if items[j] <= pivot:
            items[i], items[j] = items[j], items[i]
            i += 1
    items[i], items[high] = items[high], items[i]
    return i


def _quicksort(items: list[int], low: int, high: int) -> None:
    if low < high:
        pivot_index = random.randint(low, high)
        items[pivot_index], items[high] = items[high], items[pivot_index]
        mid = _partition(items, low, high)
        _quicksort(items, low, mid - 1)
        _quicksort(items, mid + 1, high)


def quicksort(items: list[int]) -> list[int]:
    """原地快速排序，返回同一列表。"""
    _quicksort(items, 0, len(items) - 1)
    return items


def main() -> None:
    data = [33, 10, 55, 2, 18, 40, 7]
    print(f"排序前：{data}")
    print(f"排序后：{quicksort(data)}")


if __name__ == "__main__":
    # 自测
    assert quicksort([]) == []
    assert quicksort([5]) == [5]
    assert quicksort([1, 2, 3, 4, 5]) == [1, 2, 3, 4, 5]
    assert quicksort([5, 4, 3, 2, 1]) == [1, 2, 3, 4, 5]
    assert quicksort([3, 1, 2, 1, 3, 2]) == [1, 1, 2, 2, 3, 3]
    assert quicksort([7, 7, 7, 7]) == [7, 7, 7, 7]
    assert quicksort([-3, 0, -1, 5, -2]) == [-3, -2, -1, 0, 5]
    random.seed(42)
    for _ in range(20):
        data = [random.randint(-100, 100) for _ in range(random.randint(0, 30))]
        assert quicksort(list(data)) == sorted(data)
    main()
