"""
Problem: Shortest Path in Binary Matrix
Given an n x n binary matrix grid (0 = clear, 1 = blocked), return the
length of the shortest clear path from the top-left cell (0, 0) to the
bottom-right cell (n-1, n-1). A path may move to any of the 8
neighbouring cells (including diagonals), may only visit clear cells,
and its length counts the cells visited. Return -1 if no path exists.

Example: grid = [[0, 1], [1, 0]] -> 2
         grid = [[0, 0, 0], [1, 1, 0], [1, 1, 0]] -> 4

Approach: Breadth-first search from the start cell over the 8
directions. Every step costs 1, so BFS expands cells in non-decreasing
path length and the first time the target is dequeued its distance is
optimal. Cells are marked visited when enqueued (not when dequeued)
so each cell enters the queue at most once. Blocked start or target
cells are rejected up front.

Time Complexity: O(n^2)
Space Complexity: O(n^2)
"""

from __future__ import annotations

from collections import deque

_DIRECTIONS = [(-1, -1), (-1, 0), (-1, 1), (0, -1),
               (0, 1), (1, -1), (1, 0), (1, 1)]


def shortest_path_binary_matrix(grid: list[list[int]]) -> int:
    """Return the shortest 8-directional clear path length, or -1."""
    if not grid or not grid[0]:
        return -1
    n = len(grid)
    if grid[0][0] == 1 or grid[n - 1][n - 1] == 1:
        return -1
    visited = {(0, 0)}
    queue: deque[tuple[int, int, int]] = deque([(0, 0, 1)])
    while queue:
        row, col, length = queue.popleft()
        if row == n - 1 and col == n - 1:
            return length
        for dr, dc in _DIRECTIONS:
            nr, nc = row + dr, col + dc
            if (0 <= nr < n and 0 <= nc < n
                    and grid[nr][nc] == 0 and (nr, nc) not in visited):
                visited.add((nr, nc))
                queue.append((nr, nc, length + 1))
    return -1


if __name__ == "__main__":
    assert shortest_path_binary_matrix([[0, 1], [1, 0]]) == 2
    assert shortest_path_binary_matrix(
        [[0, 0, 0], [1, 1, 0], [1, 1, 0]]) == 4
    assert shortest_path_binary_matrix([[1, 0], [0, 0]]) == -1
    assert shortest_path_binary_matrix([[0]]) == 1
    assert shortest_path_binary_matrix([]) == -1
    print("shortest_path_binary_matrix: OK")
