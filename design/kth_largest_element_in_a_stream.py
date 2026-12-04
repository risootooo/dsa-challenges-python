"""
Problem: Kth Largest Element in a Stream
Design a class that finds the kth largest value in a stream of
integers. KthLargest(k, nums) initialises with k and the initial
stream; add(val) appends val and returns the kth largest so far.
Example: KthLargest(3, [4,5,8,2]); add(3) -> 4; add(5) -> 5;
add(10) -> 5; add(9) -> 8; add(4) -> 8

Approach: Keep a min-heap holding exactly the k largest values seen.
The heap root is then the kth largest. Initial values are pushed
through the same add path; whenever the heap grows past k, its
smallest element is evicted, so the heap never holds more than k.

Time Complexity: O(log k) per add, O(n log k) to initialise
Space Complexity: O(k)
"""

from __future__ import annotations

import heapq


class KthLargest:
    """Streaming kth-largest tracker backed by a bounded min-heap."""

    def __init__(self, k: int, nums: list[int]) -> None:
        if k <= 0:
            raise ValueError("k must be positive")
        self.k = k
        self._heap: list[int] = []
        for value in nums:
            self.add(value)

    def add(self, val: int) -> int:
        """Append ``val`` and return the kth largest value so far."""
        heapq.heappush(self._heap, val)
        if len(self._heap) > self.k:
            heapq.heappop(self._heap)
        return self._heap[0]


if __name__ == "__main__":
    stream = KthLargest(3, [4, 5, 8, 2])
    assert stream.add(3) == 4
    assert stream.add(5) == 5
    assert stream.add(10) == 5
    assert stream.add(9) == 8
    assert stream.add(4) == 8
    top = KthLargest(1, [7])
    assert top.add(3) == 7
    assert top.add(9) == 9
    empty = KthLargest(2, [])
    assert empty.add(-5) == -5
    assert empty.add(-1) == -5
    assert empty.add(0) == -1
    print("kth_largest_element_in_a_stream: OK")
