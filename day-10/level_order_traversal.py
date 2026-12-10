"""Day 10: 二叉树（binary tree）——层序遍历。

按层从上到下、每层从左到右访问每个节点（广度优先搜索，BFS）。
返回按层分组的节点值列表。
"""

from __future__ import annotations

from collections import deque


class TreeNode:
    """二叉树节点。"""

    def __init__(self, val: int, left: "TreeNode | None" = None, right: "TreeNode | None" = None):
        self.val = val
        self.left = left
        self.right = right

    def __repr__(self) -> str:
        return f"TreeNode({self.val})"


def from_list(values: list[int | None]) -> TreeNode | None:
    """由层序列表建二叉树，None 表示空位。"""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    while queue and i < len(values):
        node = queue.pop(0)
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root


def level_order(root: TreeNode | None) -> list[list[int]]:
    """层序遍历：用队列做广度优先搜索，每层收集为一个列表。

    每轮先记下当前层的节点数，只处理这一层，再进入下一层，
    这样同一层的节点值自然分到一组。
    """
    if root is None:
        return []
    result: list[list[int]] = []
    queue: deque[TreeNode] = deque([root])
    while queue:
        level_size = len(queue)
        level: list[int] = []
        for _ in range(level_size):
            node = queue.popleft()
            level.append(node.val)
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
        result.append(level)
    return result


def level_order_flat(root: TreeNode | None) -> list[int]:
    """层序遍历的扁平版本：不分组，只按访问顺序返回节点值。"""
    return [val for level in level_order(root) for val in level]


if __name__ == "__main__":
    # 空树
    assert level_order(None) == []
    assert level_order_flat(None) == []
    # 单节点
    assert level_order(TreeNode(1)) == [[1]]
    assert level_order_flat(TreeNode(1)) == [1]
    # 完全二叉树 [1, 2, 3, 4, 5, 6, 7]
    tree = from_list([1, 2, 3, 4, 5, 6, 7])
    assert level_order(tree) == [[1], [2, 3], [4, 5, 6, 7]]
    assert level_order_flat(tree) == [1, 2, 3, 4, 5, 6, 7]
    # 非完全二叉树 [3, 9, 20, None, None, 15, 7]
    tree2 = from_list([3, 9, 20, None, None, 15, 7])
    assert level_order(tree2) == [[3], [9, 20], [15, 7]]
    assert level_order_flat(tree2) == [3, 9, 20, 15, 7]
    # 只有左子树的退化树
    left_only = from_list([3, 2, None, 1])
    assert level_order(left_only) == [[3], [2], [1]]
    # 只有右子树的退化树
    right_only = from_list([1, None, 2, None, 3])
    assert level_order(right_only) == [[1], [2], [3]]
    print("SELFTEST_OK")
