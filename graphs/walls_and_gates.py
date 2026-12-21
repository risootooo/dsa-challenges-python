"""
Problem: Walls and Gates
A grid holds -1 (wall), 0 (gate) or INF (empty room, 2**31 - 1).
Fill each empty room with the distance to its nearest gate; rooms
that cannot reach any gate stay INF. Return a new grid; the input
is never mutated.
Example: [[INF,-1,0,INF],[INF,INF,INF,-1],[INF,-1,INF,-1],[0,-1,INF,INF]]
-> [[3,-1,0,1],[2,2,1,-1],[1,-1,2,-1],[0,-1,3,4]]

Approach: Multi-source BFS seeded with every gate at distance 0.
The first time BFS reaches a room is via a shortest path, so one
pass fills every reachable room with its nearest-gate distance.

Time Complexity: O(rows * cols)
Space Complexity: O(rows * cols)
"""

from __future__ import annotations

from collections import deque

INF = 2**31 - 1


def walls_and_gates(rooms: list[list[int]]) -> list[list[int]]:
    """Return a copy of rooms with nearest-gate distances filled in."""
    if not rooms or not rooms[0]:
        return [row[:] for row in rooms]
    rows, cols = len(rooms), len(rooms[0])
    result = [row[:] for row in rooms]
    queue: deque[tuple[int, int]] = deque(
        (r, c) for r in range(rows) for c in range(cols) if rooms[r][c] == 0
    )
    while queue:
        r, c = queue.popleft()
        for dr, dc in ((1, 0), (-1, 0), (0, 1), (0, -1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and result[nr][nc] == INF:
                result[nr][nc] = result[r][c] + 1
                queue.append((nr, nc))
    return result


if __name__ == "__main__":
    grid = [
        [INF, -1, 0, INF],
        [INF, INF, INF, -1],
        [INF, -1, INF, -1],
        [0, -1, INF, INF],
    ]
    assert walls_and_gates(grid) == [
        [3, -1, 0, 1],
        [2, 2, 1, -1],
        [1, -1, 2, -1],
        [0, -1, 3, 4],
    ]
    assert grid[0][0] == INF  # input untouched
    assert walls_and_gates([]) == []
    assert walls_and_gates([[0]]) == [[0]]
    assert walls_and_gates([[INF]]) == [[INF]]  # no gate: unreachable
    assert walls_and_gates([[INF, -1, 0]]) == [[INF, -1, 0]]
    print("walls_and_gates: OK")
