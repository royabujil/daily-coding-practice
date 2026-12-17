# Day 17: Maximum Depth of Binary Tree

Given the root of a binary tree, return its maximum depth: the number
of nodes along the longest path from the root down to the farthest
leaf. An empty tree has depth 0.

## Approach

- `max_depth` — recursion: the depth of a tree is 1 plus the deeper of
  its two subtrees. Time O(n), space O(h) for the call stack.
- `max_depth_bfs` — iterative level-order traversal with a queue,
  counting levels. Time O(n), space O(w) for the widest level; it
  avoids recursion-depth limits on skewed trees.

## Self-test

`max_depth.py` runs assertions on import under `__main__`: fixed cases
(empty tree, single node, the classic `[3,9,20,None,None,15,7]`
example, a skewed chain) plus 300 random level-order trees checked
against an explicit-stack reference. Run it with:

```bash
python3 day-17/max_depth.py
# SELFTEST_OK
```
