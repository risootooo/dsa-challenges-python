"""
Problem: Binary Tree Vertical Order Traversal
Given the root of a binary tree, return the vertical order traversal
of its nodes' values: nodes are grouped by column (the root is column
0, a left child is one column left of its parent, a right child one
column right), columns are returned left to right, and within a column
nodes appear top to bottom (same row and column: left to right).

Example: root = [3,9,20,null,null,15,7]
         -> [[9],[3,15],[20],[7]]

Approach: BFS level by level, tagging each node with its column.
Breadth-first order visits nodes in non-decreasing row, and left
before right within a row, so appending each value to its column's
list yields exactly the required within-column order with no sorting.
Track the min/max column seen, then emit columns in that range.

Time Complexity: O(n)
Space Complexity: O(n)
"""

from __future__ import annotations

from collections import deque


class TreeNode:
    """Binary tree node (val, left, right)."""

    def __init__(
        self,
        val: int = 0,
        left: TreeNode | None = None,
        right: TreeNode | None = None,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right


def build_tree(values: list[int | None]) -> TreeNode | None:
    """Build a tree from a level-order list (None = missing node)."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue: deque[TreeNode] = deque([root])
    i = 1
    while queue and i < len(values):
        node = queue.popleft()
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])  # type: ignore[arg-type]
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])  # type: ignore[arg-type]
            queue.append(node.right)
        i += 1
    return root


def vertical_order(root: TreeNode | None) -> list[list[int]]:
    """Return node values grouped by column, leftmost column first."""
    if root is None:
        return []
    columns: dict[int, list[int]] = {}
    queue: deque[tuple[TreeNode, int]] = deque([(root, 0)])
    min_col = max_col = 0
    while queue:
        node, col = queue.popleft()
        columns.setdefault(col, []).append(node.val)
        min_col = min(min_col, col)
        max_col = max(max_col, col)
        if node.left is not None:
            queue.append((node.left, col - 1))
        if node.right is not None:
            queue.append((node.right, col + 1))
    return [columns[col] for col in range(min_col, max_col + 1)]


if __name__ == "__main__":
    assert vertical_order(build_tree([3, 9, 20, None, None, 15, 7])) == [
        [9], [3, 15], [20], [7],
    ]
    assert vertical_order(build_tree([3, 9, 8, 4, 0, 1, 7])) == [
        [4], [9], [3, 0, 1], [8], [7],
    ]
    # Edge cases: empty tree, single node, skewed chains
    assert vertical_order(None) == []
    assert vertical_order(build_tree([1])) == [[1]]
    assert vertical_order(build_tree([1, 2, None, 3])) == [[3], [2], [1]]
    assert vertical_order(build_tree([1, None, 2, None, 3])) == [[1], [2], [3]]
    print("binary_tree_vertical_order_traversal: OK")
