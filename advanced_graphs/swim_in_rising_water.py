"""
Problem: Swim in Rising Water
On an n x n grid, grid[i][j] is the elevation of cell (i, j). Rain
raises the water level over time; at time t every cell with elevation
<= t is submerged and can be swum through (4-directionally). Starting
at (0, 0), return the least time at which the bottom-right cell
(n-1, n-1) can be reached.
Example: [[0, 2], [1, 3]] -> 3
         [[0,1,2,3,4],[24,23,22,21,5],[12,13,14,15,16],
          [11,17,18,19,20],[10,9,8,7,6]] -> 16

Approach: The time needed for a path is the maximum elevation on it,
so the answer is the minimax path cost from start to target. That is
Dijkstra where a path's cost is the largest cell value seen so far
instead of a sum: pop the frontier cell with the smallest bottleneck
from a min-heap, and the first time the target is popped its
bottleneck is optimal, because every other frontier path already has
a bottleneck at least as large and extending a path can only raise
(or keep) its maximum.

Time Complexity: O(n^2 log n) — each cell is settled once, heap ops
on at most n^2 entries
Space Complexity: O(n^2) for the visited set and heap
"""

from __future__ import annotations

import heapq


def swim_in_water(grid: list[list[int]]) -> int:
    """Return the least time to swim from (0, 0) to the bottom-right.

    Raises ValueError for an empty or non-square / ragged grid.
    """
    n = len(grid)
    if n == 0 or any(len(row) != n for row in grid):
        raise ValueError("grid must be a non-empty square")

    visited: set[tuple[int, int]] = {(0, 0)}
    # Heap entries: (bottleneck so far, row, col).
    heap: list[tuple[int, int, int]] = [(grid[0][0], 0, 0)]
    while heap:
        bottleneck, row, col = heapq.heappop(heap)
        if (row, col) == (n - 1, n - 1):
            return bottleneck
        for d_row, d_col in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nxt_row, nxt_col = row + d_row, col + d_col
            if (
                0 <= nxt_row < n
                and 0 <= nxt_col < n
                and (nxt_row, nxt_col) not in visited
            ):
                visited.add((nxt_row, nxt_col))
                heapq.heappush(
                    heap,
                    (
                        max(bottleneck, grid[nxt_row][nxt_col]),
                        nxt_row,
                        nxt_col,
                    ),
                )
    raise AssertionError("unreachable: grid graph is connected")


if __name__ == "__main__":
    assert swim_in_water([[0, 2], [1, 3]]) == 3
    assert (
        swim_in_water(
            [
                [0, 1, 2, 3, 4],
                [24, 23, 22, 21, 5],
                [12, 13, 14, 15, 16],
                [11, 17, 18, 19, 20],
                [10, 9, 8, 7, 6],
            ]
        )
        == 16
    )
    # The start cell's own elevation counts towards the wait.
    assert swim_in_water([[5, 1], [1, 1]]) == 5
    # A low corridor beats a direct route over a ridge.
    assert swim_in_water([[0, 9, 9], [1, 9, 9], [2, 3, 4]]) == 4
    # Edge cases: single cell
    assert swim_in_water([[7]]) == 7
    assert swim_in_water([[0]]) == 0
    # No-solution inputs: empty, ragged, non-square
    for bad in ([], [[1, 2]], [[1], [2, 3]]):
        try:
            swim_in_water(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"expected ValueError for {bad}")
    print("swim_in_water: OK")
