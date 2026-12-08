"""
Problem: Last Stone Weight
You are given an array of integers stones where stones[i] is the weight of
the ith stone. Repeatedly take the two heaviest stones and smash them: if
they weigh x <= y, the y stone is destroyed and replaced by one of weight
y - x (or destroyed too when x == y). Return the weight of the last
remaining stone, or 0 if none remain.
Example: [2, 7, 4, 1, 8, 1] -> 1; [1] -> 1; [2, 2] -> 0

Approach: Max-heap simulated with a min-heap of negated weights. Pop the
two largest stones, and if they differ push back the negated difference.
Each smash removes at least one stone, so the loop ends with at most one
stone in the heap; its negated value (or 0 for an empty heap) is the answer.

Time Complexity: O(n log n)
Space Complexity: O(n)
"""

from __future__ import annotations

import heapq


def last_stone_weight(stones: list[int]) -> int:
    """Return the weight of the last stone after repeated smashing."""
    heap = [-stone for stone in stones]
    heapq.heapify(heap)
    while len(heap) > 1:
        largest = -heapq.heappop(heap)
        second = -heapq.heappop(heap)
        if largest != second:
            heapq.heappush(heap, -(largest - second))
    return -heap[0] if heap else 0


if __name__ == "__main__":
    assert last_stone_weight([2, 7, 4, 1, 8, 1]) == 1
    assert last_stone_weight([1]) == 1
    assert last_stone_weight([2, 2]) == 0
    assert last_stone_weight([9, 3, 2, 10]) == 0
    assert last_stone_weight([31, 26, 33, 21, 40]) == 9
    # Edge cases: empty input, single stone, all equal stones
    assert last_stone_weight([]) == 0
    assert last_stone_weight([7]) == 7
    assert last_stone_weight([5, 5, 5, 5]) == 0
    print("last_stone_weight: OK")
