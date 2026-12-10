"""
Problem: Graph Valid Tree
Given n nodes labelled 0 to n - 1 and a list of undirected edges,
return True if the edges form a valid tree: the graph must be
connected and contain no cycles. A tree on n nodes has exactly
n - 1 edges, so any other edge count fails immediately.
Example: n=5, edges=[[0,1],[0,2],[0,3],[1,4]] -> True
         n=5, edges=[[0,1],[1,2],[2,3],[1,3],[1,4]] -> False

Approach: Union-Find over the edges. First reject any edge count
other than n - 1 (too few edges cannot connect the graph, too many
must contain a cycle). Then union each edge: if an edge ever joins
two nodes already in the same set, that edge closes a cycle and the
graph is not a tree. With exactly n - 1 acyclic edges on n nodes,
connectivity follows automatically. A single node with no edges is
a valid (trivial) tree; zero or negative node counts are not.

Time Complexity: O(n * alpha(n)) for the unions, plus O(1) count check
Space Complexity: O(n)
"""

from __future__ import annotations


def valid_tree(n: int, edges: list[list[int]]) -> bool:
    """Return True iff the undirected edges form a tree on n nodes."""
    if n <= 0:
        return False
    if len(edges) != n - 1:
        return False

    parent = list(range(n))
    rank = [0] * n

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    for edge in edges:
        if len(edge) != 2:
            return False
        u, v = edge
        if not (0 <= u < n and 0 <= v < n) or u == v:
            return False
        ru, rv = find(u), find(v)
        if ru == rv:
            return False
        if rank[ru] < rank[rv]:
            ru, rv = rv, ru
        parent[rv] = ru
        if rank[ru] == rank[rv]:
            rank[ru] += 1
    return True


if __name__ == "__main__":
    assert valid_tree(5, [[0, 1], [0, 2], [0, 3], [1, 4]]) is True
    assert valid_tree(5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]) is False
    # Disconnected: n - 1 edges but one closes a cycle, leaving node 4 alone
    assert valid_tree(5, [[0, 1], [1, 2], [2, 0], [3, 4]]) is False
    # Edge cases: single node, empty graph, wrong edge counts, self-loop
    assert valid_tree(1, []) is True
    assert valid_tree(0, []) is False
    assert valid_tree(2, [[0, 1]]) is True
    assert valid_tree(2, []) is False
    assert valid_tree(3, [[0, 1], [1, 2], [0, 2]]) is False
    assert valid_tree(2, [[0, 0]]) is False
    print("graph_valid_tree: OK")
