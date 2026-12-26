"""
Problem: Unique Paths II
A robot starts at the top-left cell of an m x n grid and wants to
reach the bottom-right cell, moving only right or down. Some cells
contain obstacles (marked 1; free cells are 0) and cannot be entered.
Return the number of distinct paths from start to finish.

Example: obstacleGrid = [[0,0,0],[0,1,0],[0,0,0]] -> 2
         obstacleGrid = [[0,1],[0,0]] -> 1

Approach: Dynamic programming over cells in row-major order. The
number of ways to reach a free cell is the sum of the ways to reach
the cell above and the cell to its left; an obstacle cell gets 0,
which naturally blocks every path that would have passed through it.
Only one row of state is needed: dp[j] holds the count for the
current row's column j, so dp[j] (from above, not yet overwritten
this row... in fact overwritten in place) plus dp[j-1] (already
updated, from the left) gives the recurrence. Seeding dp[0] = 1
before the loop encodes the single empty path at the start; if the
start or finish cell itself is an obstacle the answer falls out as 0.

Time Complexity: O(m * n)
Space Complexity: O(n)
"""

from __future__ import annotations


def unique_paths_with_obstacles(obstacle_grid: list[list[int]]) -> int:
    """Return the number of right/down paths avoiding obstacle cells."""
    if not obstacle_grid or not obstacle_grid[0]:
        return 0
    cols = len(obstacle_grid[0])
    dp = [0] * cols
    dp[0] = 1
    for row in obstacle_grid:
        for j, cell in enumerate(row):
            if cell == 1:
                dp[j] = 0
            elif j > 0:
                dp[j] += dp[j - 1]
    return dp[-1]


if __name__ == "__main__":
    assert unique_paths_with_obstacles(
        [[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == 2
    assert unique_paths_with_obstacles([[0, 1], [0, 0]]) == 1
    assert unique_paths_with_obstacles([[0, 0], [1, 1], [0, 0]]) == 0
    assert unique_paths_with_obstacles([[1]]) == 0
    assert unique_paths_with_obstacles([[0]]) == 1
    assert unique_paths_with_obstacles([]) == 0
    print("unique_paths_with_obstacles: OK")
