"""Day 8: 链表（linked list）——反转单链表。

迭代三指针与递归两种做法：把每个节点的 next 指向上一个节点，
最后返回新的头节点。
"""


class ListNode:
    """单链表节点。"""

    def __init__(self, val: int, next: "ListNode | None" = None):
        self.val = val
        self.next = next

    def __repr__(self) -> str:
        return f"ListNode({self.val})"


def from_list(values: list[int]) -> ListNode | None:
    """由 Python 列表建链表。"""
    head: ListNode | None = None
    tail: ListNode | None = None
    for v in values:
        node = ListNode(v)
        if head is None:
            head = node
        else:
            tail.next = node
        tail = node
    return head


def to_list(head: ListNode | None) -> list[int]:
    """把链表转回 Python 列表，便于断言。"""
    out: list[int] = []
    cur = head
    while cur is not None:
        out.append(cur.val)
        cur = cur.next
    return out


def reverse_iterative(head: ListNode | None) -> ListNode | None:
    """迭代反转：prev / cur / nxt 三指针，逐个改 next 指向。"""
    prev: ListNode | None = None
    cur = head
    while cur is not None:
        nxt = cur.next
        cur.next = prev
        prev = cur
        cur = nxt
    return prev


def reverse_recursive(head: ListNode | None) -> ListNode | None:
    """递归反转：先反转后面的部分，再把头节点挂到尾部。"""
    if head is None or head.next is None:
        return head
    new_head = reverse_recursive(head.next)
    head.next.next = head
    head.next = None
    return new_head


def main() -> None:
    for values in [[1, 2, 3, 4, 5], [1], []]:
        print(f"{values} -> {to_list(reverse_iterative(from_list(values)))}")


if __name__ == "__main__":
    # 自测
    assert to_list(reverse_iterative(from_list([]))) == []
    assert to_list(reverse_iterative(from_list([1]))) == [1]
    assert to_list(reverse_iterative(from_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(reverse_recursive(from_list([]))) == []
    assert to_list(reverse_recursive(from_list([1]))) == [1]
    assert to_list(reverse_recursive(from_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert to_list(reverse_recursive(from_list([7, 7, 7]))) == [7, 7, 7]
    main()
