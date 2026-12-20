"""
Problem: Min Cost to Connect All Points
Given points on a 2-D plane, connect all of them so every point is
reachable from every other, minimising the total cost, where the
cost of connecting two points is their Manhattan distance
|x1 - x2| + |y1 - y2|. Return that minimum total cost.
Example: [[0,0],[2,2],[3,10],[5,2],[7,0]] -> 20;
[[3,12],[-2,5],[-4,1]] -> 18

Approach: This is a minimum spanning tree (MST) on the complete
graph whose edge weights are Manhattan distances, solved with
Prim's algorithm. Grow one tree from point 0, always adding the
cheapest edge that crosses from the tree to a point outside it —
the cut property guarantees that edge belongs to some MST, so the
greedy choice is safe at every step. A min-heap holds candidate
crossing edges; stale heap entries for points already in the tree
are skipped when popped (lazy deletion), which avoids a decrease-
key operation. Duplicate points connect at zero cost. Malformed
points (not exactly two coordinates) raise ValueError instead of
silently computing a wrong distance.

Time Complexity: O(n^2 log n) — each of the n additions relaxes
    O(n) edges, each heap push/pop costs O(log n)
Space Complexity: O(n^2) worst case for heap entries (O(n) live
    candidates, plus stale entries awaiting lazy deletion)
"""

from __future__ import annotations

import heapq


def min_cost_connect_points(points: list[list[int]]) -> int:
    """Return the minimum total Manhattan cost to connect all points.

    Raises ValueError when any point does not have exactly two
    coordinates.
    """
    for point in points:
        if len(point) != 2:
            raise ValueError(
                f"point {point!r} does not have exactly two coordinates"
            )

    n = len(points)
    if n <= 1:
        return 0

    in_tree = [False] * n
    # Heap entries are (cost to reach, point index).
    heap: list[tuple[int, int]] = [(0, 0)]
    total = 0
    connected = 0
    while heap and connected < n:
        cost, node = heapq.heappop(heap)
        if in_tree[node]:
            continue  # stale entry; a cheaper edge already added it
        in_tree[node] = True
        total += cost
        connected += 1
        x1, y1 = points[node]
        for nxt in range(n):
            if not in_tree[nxt]:
                x2, y2 = points[nxt]
                heapq.heappush(heap, (abs(x1 - x2) + abs(y1 - y2), nxt))
    return total


if __name__ == "__main__":
    assert min_cost_connect_points(
        [[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]
    ) == 20
    assert min_cost_connect_points([[3, 12], [-2, 5], [-4, 1]]) == 18
    assert min_cost_connect_points([[0, 0], [1, 1], [1, 0], [-1, 1]]) == 4
    # Edge cases: no points, single point, duplicate points (zero cost)
    assert min_cost_connect_points([]) == 0
    assert min_cost_connect_points([[5, 5]]) == 0
    assert min_cost_connect_points([[1, 1], [1, 1], [1, 1]]) == 0
    assert min_cost_connect_points([[0, 0], [0, 3]]) == 3
    # No-solution input: malformed point
    try:
        min_cost_connect_points([[0, 0], [1]])
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for malformed point")
    print("min_cost_to_connect_all_points: OK")
