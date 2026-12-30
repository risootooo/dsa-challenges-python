"""
Problem: Russian Doll Envelopes
Given envelopes as [width, height] pairs, one envelope fits inside
another only if both its width and its height are strictly smaller.
Return the maximum number of envelopes that can be nested.

Example: [[5,4],[6,4],[6,7],[2,3]] -> 3  ([2,3] < [5,4] < [6,7])
         [[1,1],[1,1],[1,1]] -> 1

Approach: Sort by width ascending and, for equal widths, height
descending. After that ordering any valid nesting chain has strictly
increasing widths automatically, and the descending-height tie-break
guarantees two envelopes of the same width can never both appear in
an increasing-height subsequence (the taller comes first). The
problem therefore reduces to a strictly increasing subsequence over
the heights, solved in O(n log n) with the patience/tails array and
bisect_left.

Time Complexity: O(n log n)
Space Complexity: O(n)
"""

from __future__ import annotations

from bisect import bisect_left


def max_envelopes(envelopes: list[list[int]]) -> int:
    """Return the largest number of envelopes that can be nested."""
    if not envelopes:
        return 0
    ordered = sorted(envelopes, key=lambda e: (e[0], -e[1]))
    tails: list[int] = []
    for _, height in ordered:
        pos = bisect_left(tails, height)
        if pos == len(tails):
            tails.append(height)
        else:
            tails[pos] = height
    return len(tails)


if __name__ == "__main__":
    assert max_envelopes([[5, 4], [6, 4], [6, 7], [2, 3]]) == 3
    assert max_envelopes([[1, 1], [1, 1], [1, 1]]) == 1
    # Edge cases: empty, single, already-nested chain
    assert max_envelopes([]) == 0
    assert max_envelopes([[3, 3]]) == 1
    assert max_envelopes([[1, 1], [2, 2], [3, 3], [4, 4]]) == 4
    # Equal widths must not nest even with increasing heights
    assert max_envelopes([[2, 1], [2, 2], [2, 3]]) == 1
    assert max_envelopes([[4, 5], [4, 6], [6, 7], [2, 3], [1, 1]]) == 4
    print("max_envelopes: OK")
