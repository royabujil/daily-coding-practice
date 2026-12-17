"""Day 17: Maximum depth of a binary tree.

Given the root of a binary tree, return its maximum depth: the number
of nodes along the longest path from the root down to the farthest
leaf. An empty tree has depth 0.

Main approach: recursion. The depth of a tree is 1 plus the deeper of
its two subtrees, which mirrors the definition directly.

Advanced version: iterative breadth-first search with a queue, counting
levels. It avoids recursion-depth limits on skewed trees.
"""

from collections import deque


class TreeNode:
    """A binary tree node."""

    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def max_depth(root):
    """Return the maximum depth of the tree rooted at ``root``.

    Time O(n), space O(h) for the call stack, where h is the height.
    """
    if root is None:
        return 0
    return 1 + max(max_depth(root.left), max_depth(root.right))


def max_depth_bfs(root):
    """Iterative level-order version of :func:`max_depth`.

    Time O(n), space O(w) for the widest level of the tree.
    """
    if root is None:
        return 0
    depth = 0
    queue = deque([root])
    while queue:
        depth += 1
        for _ in range(len(queue)):
            node = queue.popleft()
            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)
    return depth


def _build(values):
    """Build a tree from a level-order list (None marks a missing node)."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values):
            if values[i] is not None:
                node.left = TreeNode(values[i])
                queue.append(node.left)
            i += 1
        if i < len(values):
            if values[i] is not None:
                node.right = TreeNode(values[i])
                queue.append(node.right)
            i += 1
    return root


def _brute_force_depth(root):
    """Reference depth via an explicit stack of (node, depth) pairs."""
    best = 0
    stack = [(root, 0)]
    while stack:
        node, d = stack.pop()
        if node is None:
            continue
        best = max(best, d + 1)
        stack.append((node.left, d + 1))
        stack.append((node.right, d + 1))
    return best


def _self_test():
    import random

    # Fixed cases.
    assert max_depth(None) == 0
    assert max_depth_bfs(None) == 0
    assert max_depth(TreeNode(1)) == 1
    assert max_depth_bfs(TreeNode(1)) == 1
    # [3,9,20,None,None,15,7] -> depth 3.
    tree = _build([3, 9, 20, None, None, 15, 7])
    assert max_depth(tree) == 3
    assert max_depth_bfs(tree) == 3
    # A skewed chain of 5 nodes -> depth 5.
    chain = TreeNode(1, TreeNode(2, TreeNode(3, TreeNode(4, TreeNode(5)))))
    assert max_depth(chain) == 5
    assert max_depth_bfs(chain) == 5

    # Random level-order trees checked against the reference.
    rng = random.Random(20261217)
    for _ in range(300):
        size = rng.randint(0, 40)
        values = [rng.randint(0, 99) if rng.random() < 0.7 else None
                  for _ in range(size)]
        root = _build(values)
        expected = _brute_force_depth(root)
        assert max_depth(root) == expected, values
        assert max_depth_bfs(root) == expected, values

    print("SELFTEST_OK")


if __name__ == "__main__":
    _self_test()
