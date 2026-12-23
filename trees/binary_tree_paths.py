"""
Problem: Binary Tree Paths
Given the root of a binary tree, return all root-to-leaf paths in
any order, each formatted as "1->2->5".

Example: [1,2,3,null,5] -> ["1->2->5", "1->3"]

Approach: Depth-first search carrying the current path as a list.
Append the node value on entry; at a leaf (no children) join the
path into a string and record it; otherwise recurse into existing
children. Pop on exit so sibling subtrees see only their shared
prefix (backtracking). An empty tree yields no paths.

Time Complexity: O(n * h) — each leaf path is joined once
Space Complexity: O(h) extra, excluding the output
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


def binary_tree_paths(root: Optional[TreeNode]) -> list[str]:
    """All root-to-leaf paths, left subtree before right."""
    paths: list[str] = []
    path: list[str] = []

    def dfs(node: Optional[TreeNode]) -> None:
        if node is None:
            return
        path.append(str(node.val))
        if node.left is None and node.right is None:
            paths.append("->".join(path))
        else:
            dfs(node.left)
            dfs(node.right)
        path.pop()

    dfs(root)
    return paths


if __name__ == "__main__":
    assert binary_tree_paths(build_tree([1, 2, 3, None, 5])) == [
        "1->2->5", "1->3"]
    assert binary_tree_paths(build_tree([1])) == ["1"]
    assert binary_tree_paths(None) == []
    assert binary_tree_paths(build_tree([1, 2, None, 3])) == ["1->2->3"]
    assert binary_tree_paths(build_tree([-1, -2, 3])) == ["-1->-2", "-1->3"]
    print("binary_tree_paths: OK")
