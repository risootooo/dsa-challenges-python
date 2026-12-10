"""
Problem: Count Good Nodes in Binary Tree
Given the root of a binary tree, a node X is "good" if, on the path
from the root down to X, no node has a value strictly greater than
X's value. Return the number of good nodes. The root is always good.
Example: [3,1,4,3,null,1,5] -> 4 (nodes 3, 3, 4 and 5)
         [3,3,null,4,2] -> 3; [1] -> 1

Approach: One DFS carrying the maximum value seen on the current
root-to-node path. A node is good exactly when its value is at least
that running maximum; the maximum passed to its children is the
larger of the inherited maximum and the node's own value. An empty
tree has no good nodes.

Time Complexity: O(n)
Space Complexity: O(h) recursion stack, h = tree height
"""

from __future__ import annotations

from typing import Optional


class TreeNode:
    """Binary tree node."""

    def __init__(
        self,
        val: int = 0,
        left: Optional["TreeNode"] = None,
        right: Optional["TreeNode"] = None,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right


def build_tree(values: list[Optional[int]]) -> Optional[TreeNode]:
    """Build a binary tree from a level-order list (None = missing)."""
    if not values or values[0] is None:
        return None
    root = TreeNode(values[0])
    queue: list[TreeNode] = [root]
    i = 1
    while queue and i < len(values):
        node = queue.pop(0)
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])  # type: ignore[arg-type]
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])  # type: ignore[arg-type]
            queue.append(node.right)
        i += 1
    return root


def good_nodes(root: Optional[TreeNode]) -> int:
    """Return the count of nodes >= every value on their root path."""

    def dfs(node: Optional[TreeNode], path_max: int) -> int:
        if node is None:
            return 0
        count = 1 if node.val >= path_max else 0
        new_max = max(path_max, node.val)
        return count + dfs(node.left, new_max) + dfs(node.right, new_max)

    if root is None:
        return 0
    return dfs(root, root.val)


if __name__ == "__main__":
    assert good_nodes(build_tree([3, 1, 4, 3, None, 1, 5])) == 4
    assert good_nodes(build_tree([3, 3, None, 4, 2])) == 3
    assert good_nodes(build_tree([1])) == 1
    # Strictly decreasing path: only the root is good
    assert good_nodes(build_tree([5, 4, None, 3])) == 1
    # Equal values count as good (no strictly greater ancestor)
    assert good_nodes(build_tree([2, 2, 2])) == 3
    # Negative values
    assert good_nodes(build_tree([-1, -2, 0])) == 2
    # Edge cases: empty tree, single node
    assert good_nodes(None) == 0
    assert good_nodes(build_tree([])) == 0
    print("count_good_nodes_in_binary_tree: OK")
