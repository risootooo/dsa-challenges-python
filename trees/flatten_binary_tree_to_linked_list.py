"""
Problem: Flatten Binary Tree to Linked List
Given the root of a binary tree, flatten it in place into a
"linked list" following pre-order traversal: every node's left
child becomes None and its right child is the next node in
pre-order.
Example: [1,2,5,3,4,null,6] -> 1 -> 2 -> 3 -> 4 -> 5 -> 6

Approach: Morris-style rewiring. For each node with a left child,
find the rightmost node of the left subtree (the pre-order
predecessor of the node's right subtree), splice the right
subtree after it, move the left subtree to the right, and clear
the left pointer. Then advance right. Each edge is traversed a
bounded number of times and no stack or list is needed.

Time Complexity: O(n)
Space Complexity: O(1) extra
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


def flatten(root: Optional[TreeNode]) -> None:
    """Flatten the tree in place into a pre-order right-only chain."""
    node = root
    while node is not None:
        if node.left is not None:
            predecessor = node.left
            while predecessor.right is not None:
                predecessor = predecessor.right
            predecessor.right = node.right
            node.right = node.left
            node.left = None
        node = node.right


def to_list(root: Optional[TreeNode]) -> list[int]:
    """Values along the right spine; raises if any left child remains."""
    values: list[int] = []
    node = root
    while node is not None:
        if node.left is not None:
            raise ValueError("tree is not flattened: left child present")
        values.append(node.val)
        node = node.right
    return values


if __name__ == "__main__":
    root = build_tree([1, 2, 5, 3, 4, None, 6])
    flatten(root)
    assert to_list(root) == [1, 2, 3, 4, 5, 6]
    single = build_tree([0])
    flatten(single)
    assert to_list(single) == [0]
    flatten(None)  # empty tree: no-op
    left_chain = build_tree([1, 2, None, 3])
    flatten(left_chain)
    assert to_list(left_chain) == [1, 2, 3]
    print("flatten_binary_tree_to_linked_list: OK")
