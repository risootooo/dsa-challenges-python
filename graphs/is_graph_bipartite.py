"""
Problem: Is Graph Bipartite?
Given an undirected graph as an adjacency list (graph[i] lists the
neighbours of node i), return True if the nodes can be split into
two groups so that every edge connects nodes from different groups
— equivalently, the graph is 2-colourable, i.e. it contains no
odd-length cycle. The graph may be disconnected.
Example: [[1,2,3],[0,2],[0,1,3],[0,2]] -> False (triangle 0-1-2);
[[1,3],[0,2],[1,3],[0,2]] -> True (a 4-cycle)

Approach: BFS 2-colouring per connected component. Colour an
unvisited start node 0, then every neighbour must take the opposite
colour; if an edge ever joins two nodes of the same colour, that
edge closes an odd cycle and the graph is not bipartite. Because a
component's colouring is forced once the start colour is chosen,
one BFS per component decides it, and disconnected components are
checked independently. Self-loops are caught naturally: a node is
its own neighbour with the same colour. Out-of-range neighbour
labels raise ValueError instead of silently mis-colouring.

Time Complexity: O(V + E) — each node and edge is visited once
Space Complexity: O(V) for the colours and the BFS queue
"""

from __future__ import annotations

from collections import deque


def is_bipartite(graph: list[list[int]]) -> bool:
    """Return True if ``graph`` is bipartite (2-colourable).

    Raises ValueError when a neighbour label is out of range.
    """
    n = len(graph)
    for node, neighbours in enumerate(graph):
        for nxt in neighbours:
            if not 0 <= nxt < n:
                raise ValueError(
                    f"neighbour {nxt} of node {node} is out of range"
                )

    colour = [-1] * n  # -1 unvisited, else 0 or 1
    for start in range(n):
        if colour[start] != -1:
            continue
        colour[start] = 0
        queue: deque[int] = deque([start])
        while queue:
            node = queue.popleft()
            for nxt in graph[node]:
                if colour[nxt] == -1:
                    colour[nxt] = 1 - colour[node]
                    queue.append(nxt)
                elif colour[nxt] == colour[node]:
                    return False
    return True


if __name__ == "__main__":
    assert is_bipartite([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]) is False
    assert is_bipartite([[1, 3], [0, 2], [1, 3], [0, 2]]) is True
    # Odd cycle (triangle) vs even cycle (square with a diagonal-free path)
    assert is_bipartite([[1, 2], [0, 2], [0, 1]]) is False
    assert is_bipartite([[1], [0, 2], [1, 3], [2, 4], [3]]) is True
    # Disconnected: one bad component is enough to fail the whole graph
    assert is_bipartite([[1], [0], [3, 4], [2, 4], [2, 3]]) is False
    assert is_bipartite([[1], [0], [3], [2]]) is True
    # Edge cases: empty graph, single node, isolated nodes, self-loop
    assert is_bipartite([]) is True
    assert is_bipartite([[]]) is True
    assert is_bipartite([[], [], []]) is True
    assert is_bipartite([[0]]) is False
    # No-solution input: neighbour label out of range
    try:
        is_bipartite([[1], [5]])
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for out-of-range neighbour")
    print("is_graph_bipartite: OK")
