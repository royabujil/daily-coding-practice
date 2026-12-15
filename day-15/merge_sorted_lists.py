"""Day 15: 链表——合并两个有序链表。

把两个升序链表合并成一个新的升序链表，要求复用原节点（不新建节点存值），
返回合并后链表的头节点。

核心想法：双指针。两个指针各指一条链表的当前节点，每次把较小的那个
接在结果链表尾部并前进；一条先走完，另一条剩下的整体接上即可。
用一个哑节点（dummy）作结果的头，省去处理头节点的特判。
时间 O(n+m)，空间 O(1)（只改指针，不新建节点）。
附带一个递归版本：先定下头节点，剩下的交给递归。
"""

from __future__ import annotations


class ListNode:
    """单链表节点。"""

    def __init__(self, val: int = 0, nxt: "ListNode | None" = None) -> None:
        self.val = val
        self.next = nxt


def merge_two_lists(a: ListNode | None, b: ListNode | None) -> ListNode | None:
    """合并两个升序链表，复用原节点，返回新头节点。"""
    dummy = ListNode()
    tail = dummy
    while a is not None and b is not None:
        if a.val <= b.val:  # 相等时先取 a，保持稳定性
            tail.next = a
            a = a.next
        else:
            tail.next = b
            b = b.next
        tail = tail.next
    tail.next = a if a is not None else b
    return dummy.next


def merge_two_lists_recursive(a: ListNode | None, b: ListNode | None) -> ListNode | None:
    """递归版本：选较小的作头节点，其 next 是剩余部分的合并结果。"""
    if a is None:
        return b
    if b is None:
        return a
    if a.val <= b.val:
        a.next = merge_two_lists_recursive(a.next, b)
        return a
    b.next = merge_two_lists_recursive(a, b.next)
    return b


def _build(values: list[int]) -> ListNode | None:
    head: ListNode | None = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def _to_list(head: ListNode | None) -> list[int]:
    out: list[int] = []
    while head is not None:
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    import random

    # 经典例子
    assert _to_list(merge_two_lists(_build([1, 2, 4]), _build([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    assert _to_list(merge_two_lists(_build([]), _build([]))) == []
    assert _to_list(merge_two_lists(_build([]), _build([0]))) == [0]
    assert _to_list(merge_two_lists(_build([5]), _build([]))) == [5]
    assert _to_list(merge_two_lists(_build([-3, 0, 7]), _build([-1, 7, 7]))) == [-3, -1, 0, 7, 7, 7]

    # 随机对照：合并结果应等于两组值排序后的结果，两版本一致
    rng = random.Random(20261215)
    for _ in range(300):
        xs = sorted(rng.randint(-20, 20) for _ in range(rng.randint(0, 15)))
        ys = sorted(rng.randint(-20, 20) for _ in range(rng.randint(0, 15)))
        expected = sorted(xs + ys)
        assert _to_list(merge_two_lists(_build(xs), _build(ys))) == expected, (xs, ys)
        assert _to_list(merge_two_lists_recursive(_build(xs), _build(ys))) == expected, (xs, ys)
    print("SELFTEST_OK")
