"""Day 9: 二叉树（binary tree）——中序遍历。

递归与迭代两种做法：左子树、根节点、右子树的顺序访问每个节点。
"""

from __future__ import annotations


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


def inorder_recursive(root: TreeNode | None) -> list[int]:
    """递归中序遍历：左、根、右。"""
    if root is None:
        return []
    return inorder_recursive(root.left) + [root.val] + inorder_recursive(root.right)


def inorder_iterative(root: TreeNode | None) -> list[int]:
    """迭代中序遍历：用栈模拟递归，先一路向左压栈，再回溯向右。"""
    result: list[int] = []
    stack: list[TreeNode] = []
    cur = root
    while cur is not None or stack:
        while cur is not None:
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()
        result.append(cur.val)
        cur = cur.right
    return result


if __name__ == "__main__":
    # 空树
    assert inorder_recursive(None) == []
    assert inorder_iterative(None) == []
    # 单节点
    assert inorder_recursive(TreeNode(1)) == [1]
    assert inorder_iterative(TreeNode(1)) == [1]
    # 完全二叉树 [1, 2, 3, 4, 5, 6, 7]，中序应为 [4, 2, 5, 1, 6, 3, 7]
    tree = from_list([1, 2, 3, 4, 5, 6, 7])
    assert inorder_recursive(tree) == [4, 2, 5, 1, 6, 3, 7]
    assert inorder_iterative(tree) == [4, 2, 5, 1, 6, 3, 7]
    # 只有左子树的退化树
    left_only = from_list([3, 2, None, 1])
    assert inorder_recursive(left_only) == [1, 2, 3]
    assert inorder_iterative(left_only) == [1, 2, 3]
    # 只有右子树的退化树
    right_only = from_list([1, None, 2, None, 3])
    assert inorder_recursive(right_only) == [1, 2, 3]
    assert inorder_iterative(right_only) == [1, 2, 3]
    print("SELFTEST_OK")
