"""
Problem: Minimum Height Trees
Given a tree of n nodes labelled 0 to n - 1 and its undirected
edges, return the labels of all roots that give a tree of minimum
height (the tree's centre nodes; there are always one or two).
Example: n=4, edges=[[1,0],[1,2],[1,3]] -> [1];
n=6, edges=[[3,0],[3,1],[3,2],[3,4],[5,4]] -> [3,4]

Approach: Peel leaves layer by layer, like trimming an onion. Every
node of degree 1 is a leaf and can never be a centre unless almost
nothing is left, so remove all current leaves at once, decrement
their neighbours' degrees, and repeat. When at most two nodes
remain, they are exactly the centre(s): every root-to-leaf path is
balanced around them, so rooting there minimises the height. The
input edge list is never mutated. A graph that is not a tree (wrong
edge count, out-of-range label, or a cycle / disconnected pieces
that stall the peeling) raises ValueError instead of guessing.

Time Complexity: O(n) — each node and edge is processed once
Space Complexity: O(n) for the adjacency sets and degrees
"""

from __future__ import annotations

from collections import deque


def find_min_height_trees(n: int, edges: list[list[int]]) -> list[int]:
    """Return the centre node(s) of the tree, in ascending order.

    Raises ValueError when the input is not a tree on ``n`` nodes.
    """
    if n == 0:
        if edges:
            raise ValueError("edges given for an empty tree")
        return []
    if n == 1:
        if edges:
            raise ValueError("a single-node tree has no edges")
        return [0]
    if len(edges) != n - 1:
        raise ValueError("a tree on n nodes has exactly n - 1 edges")

    neighbours: list[set[int]] = [set() for _ in range(n)]
    for u, v in edges:
        if not (0 <= u < n and 0 <= v < n) or u == v:
            raise ValueError(f"invalid edge [{u}, {v}] for {n} nodes")
        if v in neighbours[u]:
            raise ValueError(f"duplicate edge [{u}, {v}]")
        neighbours[u].add(v)
        neighbours[v].add(u)

    degree = [len(adj) for adj in neighbours]
    leaves: deque[int] = deque(i for i in range(n) if degree[i] == 1)
    remaining = n
    removed = [False] * n
    while remaining > 2:
        if not leaves:
            # A cycle or a disconnected piece: no leaf left to peel.
            raise ValueError("input is not a tree (cycle or disconnected)")
        for _ in range(len(leaves)):
            leaf = leaves.popleft()
            removed[leaf] = True
            remaining -= 1
            for nxt in neighbours[leaf]:
                if not removed[nxt]:
                    degree[nxt] -= 1
                    if degree[nxt] == 1:
                        leaves.append(nxt)
    return [i for i in range(n) if not removed[i]]


if __name__ == "__main__":
    assert find_min_height_trees(4, [[1, 0], [1, 2], [1, 3]]) == [1]
    assert find_min_height_trees(
        6, [[3, 0], [3, 1], [3, 2], [3, 4], [5, 4]]
    ) == [3, 4]
    # A path's centre is its middle node (or middle pair)
    assert find_min_height_trees(5, [[0, 1], [1, 2], [2, 3], [3, 4]]) == [2]
    assert find_min_height_trees(4, [[0, 1], [1, 2], [2, 3]]) == [1, 2]
    assert find_min_height_trees(2, [[0, 1]]) == [0, 1]
    # Edge cases: empty tree, single node
    assert find_min_height_trees(0, []) == []
    assert find_min_height_trees(1, []) == [0]
    # No-solution inputs: not a tree
    for bad_n, bad_edges in [
        (3, [[0, 1]]),                    # too few edges (disconnected)
        (3, [[0, 1], [1, 2], [2, 0]]),    # too many edges (cycle)
        (4, [[0, 1], [1, 2], [2, 0]]),    # cycle plus isolated node
        (2, [[0, 2]]),                    # label out of range
        (2, [[0, 0]]),                    # self-loop
    ]:
        try:
            find_min_height_trees(bad_n, bad_edges)
        except ValueError:
            pass
        else:
            raise AssertionError(f"expected ValueError for {bad_n}, {bad_edges}")
    # Input must not be mutated
    edges = [[1, 0], [1, 2], [1, 3]]
    assert find_min_height_trees(4, edges) == [1]
    assert edges == [[1, 0], [1, 2], [1, 3]]
    print("minimum_height_trees: OK")
