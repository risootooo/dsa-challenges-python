"""
Problem: Evaluate Division
Given equations a / b = value and a list of queries c / d, return
each query's value, or -1.0 if it cannot be determined.

Example: equations=[["a","b"],["b","c"]], values=[2.0,3.0],
queries=[["a","c"],["b","a"],["a","e"],["a","a"],["x","x"]]
-> [6.0, 0.5, -1.0, 1.0, -1.0]

Approach: Model variables as graph nodes; an equation a / b = v is
an edge a -> b with weight v and the reciprocal edge b -> a with
weight 1/v. A query is answered by DFS multiplying edge weights
along any path from numerator to denominator (the product telescopes
to the ratio). Unknown variables, and pairs in different components,
yield -1.0.

Time Complexity: O(Q * (V + E)) for Q queries
Space Complexity: O(V + E)
"""

from __future__ import annotations


def calc_equation(
    equations: list[list[str]],
    values: list[float],
    queries: list[list[str]],
) -> list[float]:
    """Answer each division query, -1.0 when undeterminable."""
    if len(equations) != len(values):
        raise ValueError("equations and values must have equal length")
    graph: dict[str, list[tuple[str, float]]] = {}
    for (a, b), value in zip(equations, values):
        if value == 0:
            raise ValueError("equation values must be non-zero")
        graph.setdefault(a, []).append((b, value))
        graph.setdefault(b, []).append((a, 1.0 / value))

    def dfs(start: str, target: str) -> float:
        stack: list[tuple[str, float]] = [(start, 1.0)]
        seen = {start}
        while stack:
            node, product = stack.pop()
            if node == target:
                return product
            for nxt, weight in graph.get(node, []):
                if nxt not in seen:
                    seen.add(nxt)
                    stack.append((nxt, product * weight))
        return -1.0

    answers: list[float] = []
    for numerator, denominator in queries:
        if numerator not in graph or denominator not in graph:
            answers.append(-1.0)
        else:
            answers.append(dfs(numerator, denominator))
    return answers


if __name__ == "__main__":
    result = calc_equation(
        [["a", "b"], ["b", "c"]], [2.0, 3.0],
        [["a", "c"], ["b", "a"], ["a", "e"], ["a", "a"], ["x", "x"]])
    assert result == [6.0, 0.5, -1.0, 1.0, -1.0]
    assert calc_equation([], [], [["a", "b"]]) == [-1.0]
    assert calc_equation([["a", "b"]], [0.5], [["b", "a"]]) == [2.0]
    print("evaluate_division: OK")
