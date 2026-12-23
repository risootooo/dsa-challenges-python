"""
Problem: Subsets II
Given an integer array that may contain duplicates, return all
possible subsets (the power set) with no duplicate subsets.

Example: nums=[1,2,2] -> [[], [1], [1,2], [1,2,2], [2], [2,2]]

Approach: Sort first so duplicates sit adjacent, then start-index
DFS as in Subsets, with one guard: at each recursion level, skip a
value equal to its predecessor when that predecessor was not taken
at this level. That prunes exactly the branches that would rebuild
an already-emitted subset while still allowing repeated values to
be taken together down one path.

Time Complexity: O(n * 2^n)
Space Complexity: O(n) recursion depth, excluding the output
"""

from __future__ import annotations


def subsets_with_dup(nums: list[int]) -> list[list[int]]:
    """All distinct subsets of a multiset."""
    ordered = sorted(nums)
    result: list[list[int]] = []
    current: list[int] = []

    def dfs(start: int) -> None:
        result.append(list(current))
        for i in range(start, len(ordered)):
            if i > start and ordered[i] == ordered[i - 1]:
                continue
            current.append(ordered[i])
            dfs(i + 1)
            current.pop()

    dfs(0)
    return result


if __name__ == "__main__":
    assert sorted(subsets_with_dup([1, 2, 2])) == sorted(
        [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]])
    assert subsets_with_dup([0]) == [[], [0]]
    assert subsets_with_dup([]) == [[]]
    assert sorted(subsets_with_dup([2, 2])) == [[], [2], [2, 2]]
    print("subsets_ii: OK")
