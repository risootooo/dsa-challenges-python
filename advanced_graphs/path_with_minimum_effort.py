"""
Problem: Path With Minimum Effort
Given a grid of heights, find a route from the top-left cell to the
bottom-right cell (moving up/down/left/right) that minimises the
route's effort, where effort is the maximum absolute height
difference between any two consecutive cells on the route.

Example: [[1,2,2],[3,8,2],[5,3,5]] -> 2
         [[1,2,3],[3,8,4],[5,3,5]] -> 1
         [[1,2,1,1,1],[1,2,1,2,1],[1,2,1,2,1],[1,2,1,2,1],[1,1,1,2,1]] -> 0

Approach: Minimax Dijkstra. Treat each cell's cost as the smallest
possible largest-step needed to reach it; extending a route to a
neighbour costs max(cost so far, |height difference|). A min-heap
pops cells in increasing cost, and the first time the target is
popped its cost is optimal, exactly as in ordinary Dijkstra with
this monotone path cost.

Time Complexity: O(m * n * log(m * n))
Space Complexity: O(m * n)
"""

from __future__ import annotations

import heapq


def minimum_effort_path(heights: list[list[int]]) -> int:
    """Return the minimum possible maximum step between adjacent cells."""
    if not heights or not heights[0]:
        return 0
    rows, cols = len(heights), len(heights[0])
    best = [[float("inf")] * cols for _ in range(rows)]
    best[0][0] = 0
    heap: list[tuple[int, int, int]] = [(0, 0, 0)]
    while heap:
        effort, r, c = heapq.heappop(heap)
        if effort > best[r][c]:
            continue
        if r == rows - 1 and c == cols - 1:
            return effort
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                step = abs(heights[nr][nc] - heights[r][c])
                new_effort = max(effort, step)
                if new_effort < best[nr][nc]:
                    best[nr][nc] = new_effort
                    heapq.heappush(heap, (new_effort, nr, nc))
    return int(best[-1][-1])


if __name__ == "__main__":
    assert minimum_effort_path([[1, 2, 2], [3, 8, 2], [5, 3, 5]]) == 2
    assert minimum_effort_path([[1, 2, 3], [3, 8, 4], [5, 3, 5]]) == 1
    assert minimum_effort_path(
        [[1, 2, 1, 1, 1], [1, 2, 1, 2, 1], [1, 2, 1, 2, 1],
         [1, 2, 1, 2, 1], [1, 1, 1, 2, 1]]) == 0
    # Edge cases: empty, single cell, single row, single column
    assert minimum_effort_path([]) == 0
    assert minimum_effort_path([[7]]) == 0
    assert minimum_effort_path([[1, 10, 3]]) == 9
    assert minimum_effort_path([[1], [10], [3]]) == 9
    # A flat detour beats one big climb even though it is longer
    assert minimum_effort_path([[1, 100], [1, 1]]) == 0
    print("minimum_effort_path: OK")
