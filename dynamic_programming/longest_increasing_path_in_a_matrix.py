"""
Problem: Longest Increasing Path in a Matrix
Given an m x n integer matrix, return the length of the longest
strictly increasing path, moving 4-directionally (up/down/left/right)
from each cell. You may start and end at any cell.
Example: [[9, 9, 4], [6, 6, 8], [2, 1, 1]] -> 4  (1 -> 2 -> 6 -> 9)
         [[3, 4, 5], [3, 2, 6], [2, 2, 1]] -> 4  (3 -> 4 -> 5 -> 6)
         [[1]] -> 1

Approach: Depth-first search from every cell, but memoise the answer
for each cell: the longest increasing path starting there is 1 plus
the best answer among strictly larger neighbours (or 1 if there are
none). Because moves only go to larger values, the dependency graph
is acyclic, so memoised DFS never revisits a cell on its own stack
and each cell is computed exactly once — the naive exponential search
collapses to one visit per cell.

Time Complexity: O(m * n) — each cell is computed once and inspects
four neighbours
Space Complexity: O(m * n) for the memo table (plus recursion depth
bounded by the longest path)
"""

from __future__ import annotations

import sys


def longest_increasing_path(matrix: list[list[int]]) -> int:
    """Return the length of the longest strictly increasing path.

    An empty matrix (or one with empty rows) yields 0. Raises
    ValueError for a ragged matrix.
    """
    if not matrix or not matrix[0]:
        return 0
    rows, cols = len(matrix), len(matrix[0])
    if any(len(row) != cols for row in matrix):
        raise ValueError("matrix must be rectangular")

    # A path can visit every cell, so allow recursion that deep.
    if sys.getrecursionlimit() < rows * cols + 100:
        sys.setrecursionlimit(rows * cols + 100)

    memo: list[list[int]] = [[0] * cols for _ in range(rows)]

    def dfs(row: int, col: int) -> int:
        if memo[row][col]:
            return memo[row][col]
        best = 1
        for d_row, d_col in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nxt_row, nxt_col = row + d_row, col + d_col
            if (
                0 <= nxt_row < rows
                and 0 <= nxt_col < cols
                and matrix[nxt_row][nxt_col] > matrix[row][col]
            ):
                best = max(best, 1 + dfs(nxt_row, nxt_col))
        memo[row][col] = best
        return best

    return max(dfs(row, col) for row in range(rows) for col in range(cols))


if __name__ == "__main__":
    assert longest_increasing_path([[9, 9, 4], [6, 6, 8], [2, 1, 1]]) == 4
    assert longest_increasing_path([[3, 4, 5], [3, 2, 6], [2, 2, 1]]) == 4
    # Equal neighbours do not extend a path (strictly increasing).
    assert longest_increasing_path([[1, 1], [1, 1]]) == 1
    # A snake that visits every cell.
    assert longest_increasing_path([[1, 2, 3], [6, 5, 4], [7, 8, 9]]) == 9
    # Single row / single column.
    assert longest_increasing_path([[1, 2, 4, 3]]) == 3
    assert longest_increasing_path([[4], [3], [2], [1]]) == 4
    # Edge cases: empty, single cell
    assert longest_increasing_path([]) == 0
    assert longest_increasing_path([[]]) == 0
    assert longest_increasing_path([[1]]) == 1
    # No-solution input: ragged matrix
    try:
        longest_increasing_path([[1, 2], [3]])
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for ragged matrix")
    print("longest_increasing_path: OK")
