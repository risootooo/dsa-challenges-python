"""
Problem: Minimum Path Sum
Given an m x n grid of non-negative numbers, find a path from the
top-left cell to the bottom-right cell that minimises the sum of the
numbers along the path. You may only move right or down.

Example: [[1,3,1],[1,5,1],[4,2,1]] -> 7   (1 -> 3 -> 1 -> 1 -> 1)
         [[1,2,3],[4,5,6]] -> 12          (1 -> 2 -> 3 -> 6)

Approach: Dynamic programming on the grid. The cheapest way to reach
a cell comes from above or from the left, whichever accumulated sum
is smaller, so dp[r][c] = grid[r][c] + min(dp[r-1][c], dp[r][c-1]).
Only the previous row is needed, so keep one rolling row: dp[c]
holds the best sum to the cell above before it is overwritten, and
dp[c-1] already holds the best sum to the cell on the left.

Time Complexity: O(m * n)
Space Complexity: O(n)
"""

from __future__ import annotations


def min_path_sum(grid: list[list[int]]) -> int:
    """Return the minimum sum of a right/down path across the grid."""
    if not grid or not grid[0]:
        return 0
    cols = len(grid[0])
    dp = [0] * cols
    for r, row in enumerate(grid):
        for c, value in enumerate(row):
            if r == 0 and c == 0:
                dp[c] = value
            elif r == 0:
                dp[c] = dp[c - 1] + value
            elif c == 0:
                dp[c] += value
            else:
                dp[c] = min(dp[c], dp[c - 1]) + value
    return dp[-1]


if __name__ == "__main__":
    assert min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7
    assert min_path_sum([[1, 2, 3], [4, 5, 6]]) == 12
    # Edge cases: empty, single cell, single row, single column
    assert min_path_sum([]) == 0
    assert min_path_sum([[5]]) == 5
    assert min_path_sum([[1, 2, 3]]) == 6
    assert min_path_sum([[1], [2], [3]]) == 6
    # The cheap route detours around the expensive centre
    assert min_path_sum([[1, 100, 1], [1, 100, 1], [1, 1, 1]]) == 5
    print("min_path_sum: OK")
