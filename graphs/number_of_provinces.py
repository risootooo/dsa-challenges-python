"""
Problem: Number of Provinces
There are n cities, some directly connected and some not. A province
is a group of directly or indirectly connected cities, with no
connections to cities outside the group. Given the n x n adjacency
matrix is_connected (is_connected[i][j] == 1 means cities i and j
are directly connected, and is_connected[i][i] == 1), return the
total number of provinces.
Example: [[1,1,0],[1,1,0],[0,0,1]] -> 2; [[1,0,0],[0,1,0],[0,0,1]] -> 3

Approach: Connected components on an undirected graph. Scan every
city; each time a city has not been visited yet it starts a new
province, so increment the count and flood the whole component with
an iterative DFS over the adjacency row, marking cities visited so
each province is counted exactly once. A malformed (non-square)
matrix has no well-defined provinces and returns 0.

Time Complexity: O(n^2)
Space Complexity: O(n)
"""

from __future__ import annotations


def find_circle_num(is_connected: list[list[int]]) -> int:
    """Return the number of connected components (provinces)."""
    if not is_connected:
        return 0
    n = len(is_connected)
    if any(len(row) != n for row in is_connected):
        return 0
    visited: set[int] = set()

    def dfs(start: int) -> None:
        stack = [start]
        visited.add(start)
        while stack:
            city = stack.pop()
            for neighbour in range(n):
                if is_connected[city][neighbour] == 1 and neighbour not in visited:
                    visited.add(neighbour)
                    stack.append(neighbour)

    provinces = 0
    for city in range(n):
        if city not in visited:
            provinces += 1
            dfs(city)
    return provinces


if __name__ == "__main__":
    assert find_circle_num([[1, 1, 0], [1, 1, 0], [0, 0, 1]]) == 2
    assert find_circle_num([[1, 0, 0], [0, 1, 0], [0, 0, 1]]) == 3
    assert find_circle_num([[1, 1, 1], [1, 1, 1], [1, 1, 1]]) == 1
    # Transitive connection: 0-1 and 1-2 merge all three into one
    assert find_circle_num([[1, 1, 0], [1, 1, 1], [0, 1, 1]]) == 1
    # Edge cases: empty input, single city, non-square matrix
    assert find_circle_num([]) == 0
    assert find_circle_num([[1]]) == 1
    assert find_circle_num([[0]]) == 1
    assert find_circle_num([[1, 1], [1]]) == 0
    print("number_of_provinces: OK")
