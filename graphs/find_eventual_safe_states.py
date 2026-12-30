"""
Problem: Find Eventual Safe States
A directed graph is given as an adjacency list: graph[i] lists the
nodes node i points to. A node is terminal if it has no outgoing
edges, and safe if every path starting from it eventually reaches a
terminal node (equivalently, no path from it reaches a cycle).
Return all safe nodes in ascending order.

Example: [[1,2],[2,3],[5],[0],[5],[],[]] -> [2,4,5,6]
         [[1,2,3,4],[1,2],[3,4],[0,4],[]] -> [4]

Approach: Reverse the edges and peel from the terminals, Kahn-style.
Terminal nodes are safe. In the reversed graph, a node whose every
successor is already known safe becomes safe too; track each node's
remaining out-degree and enqueue it when that count reaches zero.
Nodes on, or able to reach, a cycle never reach zero out-degree, so
they are exactly the unsafe nodes left over.

Time Complexity: O(V + E)
Space Complexity: O(V + E)
"""

from __future__ import annotations

from collections import deque


def eventual_safe_nodes(graph: list[list[int]]) -> list[int]:
    """Return the sorted list of nodes from which no cycle is reachable."""
    n = len(graph)
    reverse: list[list[int]] = [[] for _ in range(n)]
    out_degree = [0] * n
    for node, neighbours in enumerate(graph):
        out_degree[node] = len(neighbours)
        for nxt in neighbours:
            reverse[nxt].append(node)

    queue: deque[int] = deque(i for i in range(n) if out_degree[i] == 0)
    safe = [False] * n
    while queue:
        node = queue.popleft()
        safe[node] = True
        for prev in reverse[node]:
            out_degree[prev] -= 1
            if out_degree[prev] == 0:
                queue.append(prev)
    return [i for i in range(n) if safe[i]]


if __name__ == "__main__":
    assert eventual_safe_nodes(
        [[1, 2], [2, 3], [5], [0], [5], [], []]) == [2, 4, 5, 6]
    assert eventual_safe_nodes(
        [[1, 2, 3, 4], [1, 2], [3, 4], [0, 4], []]) == [4]
    # Edge cases: empty graph, single terminal, single self-loop
    assert eventual_safe_nodes([]) == []
    assert eventual_safe_nodes([[]]) == [0]
    assert eventual_safe_nodes([[0]]) == []
    # A pure cycle has no safe nodes; a chain into a terminal is all safe
    assert eventual_safe_nodes([[1], [2], [0]]) == []
    assert eventual_safe_nodes([[1], [2], []]) == [0, 1, 2]
    print("eventual_safe_nodes: OK")
