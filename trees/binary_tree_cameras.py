"""
Problem: Binary Tree Cameras
Place the minimum number of cameras on tree nodes so that every
node is monitored: a camera monitors its own node, its parent, and
its immediate children.

Example: [0,0,null,0,0] -> 1
         [0,0,null,0,null,0,null,null,0] -> 2

Approach: Greedy post-order with three states per node, decided
bottom-up because a leaf's parent is always at least as good a
camera spot as the leaf itself (it also covers the grandparent).
State 0 = this node still needs a camera on its parent to be
covered; state 1 = this node has a camera; state 2 = this node is
covered without a camera. A missing child counts as covered (2).
If either child is in state 0, this node must take a camera (1);
else if either child has a camera, this node is covered (2);
otherwise both children are merely covered, so this node asks its
parent for help (0). A root left in state 0 gets one final camera.

Time Complexity: O(n)
Space Complexity: O(h) recursion stack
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


def min_camera_cover(root: Optional[TreeNode]) -> int:
    """Minimum cameras so every node is monitored."""
    cameras = 0

    def dfs(node: Optional[TreeNode]) -> int:
        nonlocal cameras
        if node is None:
            return 2  # nothing to cover
        left = dfs(node.left)
        right = dfs(node.right)
        if left == 0 or right == 0:
            cameras += 1
            return 1  # camera here covers parent and children
        if left == 1 or right == 1:
            return 2  # covered by a child's camera
        return 0  # children covered; ask the parent

    if dfs(root) == 0:
        cameras += 1
    return cameras


if __name__ == "__main__":
    assert min_camera_cover(build_tree([0, 0, None, 0, 0])) == 1
    assert min_camera_cover(
        build_tree([0, 0, None, 0, None, 0, None, None, 0])) == 2
    assert min_camera_cover(None) == 0
    assert min_camera_cover(build_tree([0])) == 1
    assert min_camera_cover(build_tree([0, 0, 0])) == 1
    print("binary_tree_cameras: OK")
