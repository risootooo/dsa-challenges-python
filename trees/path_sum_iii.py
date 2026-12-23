"""
Problem: Path Sum III
Count downward paths (parent to child, any start, any end) in a
binary tree whose node values sum to a target.

Example: [10,5,-3,3,2,null,11,3,-2,null,1], target=8 -> 3

Approach: Prefix sums along the root path, as in Subarray Sum
Equals K but on a tree. Carry the running sum and a frequency map
of prefix sums seen on the current root-to-node chain (seeded with
{0: 1}); each node adds count[running - target] paths ending here,
then registers its own prefix before recursing and removes it on
exit so sibling subtrees never see each other's prefixes.

Time Complexity: O(n)
Space Complexity: O(h) extra for the prefix map on one root path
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


def path_sum(root: Optional[TreeNode], target_sum: int) -> int:
    """Number of downward paths summing to target_sum."""
    prefix_counts: dict[int, int] = {0: 1}
    total = 0

    def dfs(node: Optional[TreeNode], running: int) -> None:
        nonlocal total
        if node is None:
            return
        running += node.val
        total += prefix_counts.get(running - target_sum, 0)
        prefix_counts[running] = prefix_counts.get(running, 0) + 1
        dfs(node.left, running)
        dfs(node.right, running)
        prefix_counts[running] -= 1

    dfs(root, 0)
    return total


if __name__ == "__main__":
    tree = build_tree([10, 5, -3, 3, 2, None, 11, 3, -2, None, 1])
    assert path_sum(tree, 8) == 3
    assert path_sum(build_tree([5, 4, 8, 11, None, 13, 4, 7, 2,
                                 None, None, 5, 1]), 22) == 3
    assert path_sum(None, 0) == 0
    assert path_sum(build_tree([1]), 1) == 1
    assert path_sum(build_tree([1]), 2) == 0
    print("path_sum_iii: OK")
