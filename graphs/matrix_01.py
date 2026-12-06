"""
Problem: 01 Matrix
Given an m x n binary matrix, return a matrix of the same shape where
each cell holds the distance to the nearest 0. The distance between two
adjacent cells (up/down/left/right) is 1. If the matrix contains no 0,
every cell is unreachable and its distance is -1.
Example: [[0,0,0],[0,1,0],[1,1,1]] -> [[0,0,0],[0,1,0],[1,2,1]];
[[0,0,0],[0,1,0],[0,0,0]] -> [[0,0,0],[0,1,0],[0,0,0]]

Approach: Multi-source BFS. Seed the queue with every 0 cell at distance
0, then expand level by level: the first time a cell is reached is via a
shortest path, because all sources expand in lockstep. Cells never
reached keep distance -1. The input matrix is never mutated; a fresh
distance matrix is built.

Time Complexity: O(rows * cols)
Space Complexity: O(rows * cols)
"""

from __future__ import annotations

from collections import deque


def update_matrix(mat: list[list[int]]) -> list[list[int]]:
    """Distance of each cell to the nearest 0 (-1 if there is no 0)."""
    if not mat or not mat[0]:
        return []
    rows, cols = len(mat), len(mat[0])
    dist = [[-1] * cols for _ in range(rows)]
    queue: deque[tuple[int, int]] = deque()
    for r in range(rows):
        for c in range(cols):
            if mat[r][c] == 0:
                dist[r][c] = 0
                queue.append((r, c))
    while queue:
        r, c = queue.popleft()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and dist[nr][nc] == -1:
                dist[nr][nc] = dist[r][c] + 1
                queue.append((nr, nc))
    return dist


if __name__ == "__main__":
    mat = [[0, 0, 0], [0, 1, 0], [1, 1, 1]]
    assert update_matrix(mat) == [[0, 0, 0], [0, 1, 0], [1, 2, 1]]
    assert mat == [[0, 0, 0], [0, 1, 0], [1, 1, 1]]  # input untouched
    assert update_matrix([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
    assert update_matrix([[0]]) == [[0]]
    assert update_matrix([[1]]) == [[-1]]
    assert update_matrix([[1, 1], [1, 1]]) == [[-1, -1], [-1, -1]]
    assert update_matrix([]) == []
    print("matrix_01: OK")
