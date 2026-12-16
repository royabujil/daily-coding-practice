"""Day 16: 链表——环形链表。

判断一条单链表里有没有环：某个节点的 next 指回了前面出现过的节点，
顺着走永远走不到 None。

核心想法：快慢指针（Floyd 判圈）。慢指针每次走一步，快指针每次走两步。
没有环时快指针先走到 None；有环时快指针会从后面追上慢指针，两者相遇。
时间 O(n)，空间 O(1)，不用额外的集合记走过的节点。
附带进阶版本：不但判断有没有环，还找出环的入口节点——相遇后把一个指针
放回头节点，两指针同速前进，再次相遇处就是入口。
"""

from __future__ import annotations


class ListNode:
    """单链表节点。"""

    def __init__(self, val: int = 0, nxt: "ListNode | None" = None) -> None:
        self.val = val
        self.next = nxt


def has_cycle(head: ListNode | None) -> bool:
    """快慢指针判环：快指针走两步、慢指针走一步，相遇即有环。"""
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            return True
    return False


def find_cycle_entry(head: ListNode | None) -> ListNode | None:
    """进阶：返回环的入口节点，没有环时返回 None。

    快慢指针相遇后，把一个指针放回头节点，两指针每次各走一步，
    再次相遇的节点就是入口。原理：设头到入口距离为 a、入口到相遇点
    距离为 b、环长为 c，相遇时快指针比慢指针多走了整数圈，
    推出 a 与 c-b 同余，所以从头和从相遇点同速走会在入口相遇。
    """
    slow = fast = head
    while fast is not None and fast.next is not None:
        slow = slow.next
        fast = fast.next.next
        if slow is fast:
            break
    else:
        return None  # 快指针走到了 None，没有环
    p = head
    while p is not slow:
        p = p.next
        slow = slow.next
    return p


def _build(values: list[int], cycle_at: int = -1) -> ListNode | None:
    """按 values 建链表；cycle_at >= 0 时尾节点指回第 cycle_at 个节点。"""
    nodes = [ListNode(v) for v in values]
    for i in range(len(nodes) - 1):
        nodes[i].next = nodes[i + 1]
    if nodes and cycle_at >= 0:
        nodes[-1].next = nodes[cycle_at]
    return nodes[0] if nodes else None


def _brute_has_cycle(head: ListNode | None) -> bool:
    """暴力对照：用集合记走过的节点，重复出现即有环。"""
    seen: set[int] = set()
    while head is not None:
        if id(head) in seen:
            return True
        seen.add(id(head))
        head = head.next
    return False


if __name__ == "__main__":
    import random

    # 经典例子
    assert has_cycle(_build([])) is False
    assert has_cycle(_build([1])) is False
    assert has_cycle(_build([1], cycle_at=0)) is True  # 单节点自环
    assert has_cycle(_build([3, 2, 0, -4], cycle_at=1)) is True
    assert has_cycle(_build([1, 2], cycle_at=0)) is True
    assert has_cycle(_build([1, 2, 3])) is False
    assert find_cycle_entry(_build([3, 2, 0, -4], cycle_at=1)).val == 2
    assert find_cycle_entry(_build([1, 2], cycle_at=0)).val == 1
    assert find_cycle_entry(_build([1, 2, 3])) is None

    # 随机对照：与集合暴力解比对有无环，进阶版的入口值也要对得上
    rng = random.Random(20261216)
    for _ in range(300):
        n = rng.randint(0, 20)
        values = [rng.randint(-20, 20) for _ in range(n)]
        cycle_at = rng.randint(0, n - 1) if n and rng.random() < 0.5 else -1
        head = _build(values, cycle_at=cycle_at)
        assert has_cycle(head) == _brute_has_cycle(head), (values, cycle_at)
        entry = find_cycle_entry(head)
        if cycle_at >= 0:
            assert entry is not None and entry.val == values[cycle_at], (values, cycle_at)
        else:
            assert entry is None, (values, cycle_at)
    print("SELFTEST_OK")
