"""
Problem: Trapping Rain Water II
Given an m x n grid of non-negative heights, return how much water
can be trapped after raining. Water in a cell is held up to the
lowest "escape height" on any path from that cell to the border —
the minimum over paths of the maximum height along the path — minus
the cell's own height (if positive).

Example: height_map = [[1,4,3,1,3,2],
                       [3,2,1,3,2,4],
                       [2,3,3,2,3,1]]
         -> 4

Approach: Dijkstra-like boundary expansion with a min-heap. Seed the
heap with every border cell at its own height (water escapes there
for free) and mark them visited. Repeatedly pop the lowest boundary
cell: it is the cheapest escape route for its unvisited neighbours,
so a neighbour lower than it traps the difference, and the neighbour
joins the boundary at max(its height, the popped height) — the water
level it now presents to the next ring inward. Processing in
non-decreasing boundary height is what makes the first visit final,
exactly as in Dijkstra.

Time Complexity: O(m·n log(m·n))
Space Complexity: O(m·n)
"""

from __future__ import annotations

import heapq


def trap_rain_water(height_map: list[list[int]]) -> int:
    """Return total trapped water volume for the height map."""
    if not height_map or not height_map[0]:
        return 0
    rows, cols = len(height_map), len(height_map[0])
    if rows < 3 or cols < 3:
        return 0  # every cell is on the border; nothing can be held
    visited = [[False] * cols for _ in range(rows)]
    heap: list[tuple[int, int, int]] = []  # (boundary height, r, c)
    for r in range(rows):
        for c in (0, cols - 1):
            heapq.heappush(heap, (height_map[r][c], r, c))
            visited[r][c] = True
    for c in range(1, cols - 1):
        for r in (0, rows - 1):
            heapq.heappush(heap, (height_map[r][c], r, c))
            visited[r][c] = True

    trapped = 0
    while heap:
        height, r, c = heapq.heappop(heap)
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and not visited[nr][nc]:
                visited[nr][nc] = True
                cell = height_map[nr][nc]
                if cell < height:
                    trapped += height - cell
                heapq.heappush(heap, (max(cell, height), nr, nc))
    return trapped


if __name__ == "__main__":
    assert trap_rain_water([
        [1, 4, 3, 1, 3, 2],
        [3, 2, 1, 3, 2, 4],
        [2, 3, 3, 2, 3, 1],
    ]) == 4
    assert trap_rain_water([
        [3, 3, 3, 3, 3],
        [3, 2, 2, 2, 3],
        [3, 2, 1, 2, 3],
        [3, 2, 2, 2, 3],
        [3, 3, 3, 3, 3],
    ]) == 10
    # Edge cases: empty, single row/column, flat, no basin
    assert trap_rain_water([]) == 0
    assert trap_rain_water([[5]]) == 0
    assert trap_rain_water([[3, 0, 3]]) == 0
    assert trap_rain_water([[2, 2, 2], [2, 2, 2], [2, 2, 2]]) == 0
    assert trap_rain_water([[1, 1, 1], [1, 0, 1], [1, 1, 1]]) == 1
    # A low gap in the rim drains the basin to the gap's height
    assert trap_rain_water([
        [3, 3, 1, 3, 3],
        [3, 0, 0, 0, 3],
        [3, 3, 3, 3, 3],
    ]) == 3
    print("trapping_rain_water_ii: OK")
