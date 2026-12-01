"""
Problem: Combination Sum II
Given a collection of candidate numbers (which may contain
duplicates) and a target, return all unique combinations of the
candidates that sum to the target. Each candidate may be used at
most once in a combination, and the result must not contain
duplicate combinations.
Example: candidates [10,1,2,7,6,1,5], target 8 ->
[[1,1,6],[1,2,5],[1,7],[2,6]];
candidates [2,5,2,1,2], target 5 -> [[1,2,2],[5]]

Approach: Sort the candidates, then depth-first backtrack with a
start index so each element is used at most once and combinations
are generated in non-decreasing order. The duplicate trap: at one
recursion level, if the same value appears again after its first
occurrence at that level was skipped, taking it would rebuild a
combination already produced — so skip any candidate equal to the
previous one at the same level (i > start and
candidates[i] == candidates[i - 1]). Branches prune as soon as a
candidate exceeds the remaining target, which the sorted order
makes safe.

Time Complexity: O(2^n) worst case, n = candidates (bounded by the
number of valid combinations)
Space Complexity: O(n) recursion depth, excluding the output
"""

from __future__ import annotations


def combination_sum2(candidates: list[int], target: int) -> list[list[int]]:
    """All unique combinations of ``candidates`` summing to ``target``,
    using each candidate at most once."""
    if target < 0:
        return []
    if target == 0:
        return [[]]
    ordered = sorted(c for c in candidates if c > 0)
    results: list[list[int]] = []
    current: list[int] = []

    def backtrack(start: int, remaining: int) -> None:
        if remaining == 0:
            results.append(list(current))
            return
        for i in range(start, len(ordered)):
            value = ordered[i]
            if value > remaining:
                break
            # Same value as the previous candidate at this level: the
            # combinations it would start were already generated.
            if i > start and ordered[i] == ordered[i - 1]:
                continue
            current.append(value)
            backtrack(i + 1, remaining - value)
            current.pop()

    backtrack(0, target)
    return results


if __name__ == "__main__":
    assert combination_sum2([10, 1, 2, 7, 6, 1, 5], 8) == [
        [1, 1, 6],
        [1, 2, 5],
        [1, 7],
        [2, 6],
    ]
    assert combination_sum2([2, 5, 2, 1, 2], 5) == [[1, 2, 2], [5]]
    # Duplicates in the input never produce duplicate combinations
    assert combination_sum2([1, 1, 1], 2) == [[1, 1]]
    assert combination_sum2([1, 1, 1], 3) == [[1, 1, 1]]
    # No-solution and edge cases
    assert combination_sum2([2], 1) == []
    assert combination_sum2([5], 5) == [[5]]
    assert combination_sum2([], 5) == []
    assert combination_sum2([2, 3], 0) == [[]]
    print("combination_sum2: OK")
