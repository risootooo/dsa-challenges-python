"""
Problem: Balanced Binary Tree
Given a binary tree, determine if it is height-balanced: a binary tree
in which the left and right subtrees of every node differ in height
by no more than 1.
Example: [3,9,20,null,null,15,7] -> True; [1,2,2,3,3,null,null,4,4]
-> False; [] -> True

Approach: One bottom-up DFS that returns each subtree's height, or -1
as a sentinel once any node is found unbalanced. A parent propagates
-1 immediately, so the check short-circuits instead of recomputing
heights top-down (which would be O(n^2) on a skewed tree).

Time Complexity: O(n)
Space Complexity: O(h) recursion stack, h = height of the tree
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass
class TreeNode:
    val: int
    left: TreeNode | None = field(default=None)
    right: TreeNode | None = field(default=None)


def _height_or_unbalanced(node: TreeNode | None) -> int:
    if node is None:
        return 0
    left = _height_or_unbalanced(node.left)
    if left == -1:
        return -1
    right = _height_or_unbalanced(node.right)
    if right == -1 or abs(left - right) > 1:
        return -1
    return 1 + max(left, right)


def is_balanced(root: TreeNode | None) -> bool:
    """Return True iff every node's subtree heights differ by <= 1."""
    return _height_or_unbalanced(root) != -1


if __name__ == "__main__":
    balanced = TreeNode(3, TreeNode(9), TreeNode(20, TreeNode(15), TreeNode(7)))
    assert is_balanced(balanced) is True
    unbalanced = TreeNode(
        1,
        TreeNode(2, TreeNode(3, TreeNode(4), TreeNode(4)), TreeNode(3)),
        TreeNode(2),
    )
    assert is_balanced(unbalanced) is False
    deep = TreeNode(1, TreeNode(2, TreeNode(3, TreeNode(4))), TreeNode(2))
    assert is_balanced(deep) is False
    assert is_balanced(None) is True
    assert is_balanced(TreeNode(1)) is True
    assert is_balanced(TreeNode(1, TreeNode(2, TreeNode(3)))) is False
    print("balanced_binary_tree: OK")
