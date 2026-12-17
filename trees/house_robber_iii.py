"""
Problem: House Robber III
Houses form a binary tree. Robbing a house prevents robbing its
direct children (the alarm links parent and child). Given the root
and each node's amount, return the maximum total that can be robbed
without robbing two directly linked houses.
Example: [3,2,3,null,3,null,1] -> 7  (3 + 3 + 1)
         [3,4,5,1,3,null,1] -> 9  (4 + 5)

Approach: Tree DP returning a pair per node: (best total if this
node is robbed, best total if it is skipped). Robbing a node adds
its value to the children's skipped totals; skipping it lets each
child take its own better of the two states. One post-order pass
combines children before deciding the parent, so no subtree is
ever recomputed — the naive rob/skip recursion without the pair
re-solves grandchildren exponentially often. An empty tree yields
0, and negative amounts are simply never worth robbing.

Time Complexity: O(n) — each node visited once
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


def rob(root: Optional[TreeNode]) -> int:
    """Return the maximum rob-able total with no parent-child pair."""

    def dfs(node: Optional[TreeNode]) -> tuple[int, int]:
        """Return (best if node robbed, best if node skipped)."""
        if node is None:
            return (0, 0)
        left_rob, left_skip = dfs(node.left)
        right_rob, right_skip = dfs(node.right)
        robbed = node.val + left_skip + right_skip
        skipped = max(left_rob, left_skip) + max(right_rob, right_skip)
        return (robbed, skipped)

    return max(dfs(root))


if __name__ == "__main__":
    assert rob(build_tree([3, 2, 3, None, 3, None, 1])) == 7
    assert rob(build_tree([3, 4, 5, 1, 3, None, 1])) == 9
    # Grandchildren can outweigh a rich root's children
    assert rob(build_tree([4, 1, None, 2, None, 3])) == 7
    # A chain alternates: take every other house
    assert rob(build_tree([2, None, 3, None, 4, None, 5])) == 8
    # All zeros / negative amounts: rob nothing
    assert rob(build_tree([0, 0, 0])) == 0
    assert rob(build_tree([-5, -1, -2])) == 0
    # Edge cases: empty tree, single house
    assert rob(None) == 0
    assert rob(build_tree([])) == 0
    assert rob(build_tree([7])) == 7
    print("house_robber_iii: OK")
