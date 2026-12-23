"""
Problem: Find K Pairs with Smallest Sums
Given two sorted arrays, return the k pairs (one element from each)
with the smallest sums, in ascending sum order.

Example: nums1=[1,7,11], nums2=[2,4,6], k=3 -> [[1,2],[1,4],[1,6]]

Approach: Row-merge with a min-heap, like merging sorted lists.
Each row i of the pair grid (nums1[i] fixed, nums2 index advancing)
is sorted, so seed the heap with the first cell of the first k
rows; repeatedly pop the smallest pair and push its right neighbour
in the same row. Only k pops are needed, never the full grid.

Time Complexity: O(k log k)
Space Complexity: O(k)
"""

from __future__ import annotations

import heapq


def k_smallest_pairs(
    nums1: list[int], nums2: list[int], k: int
) -> list[list[int]]:
    """The k smallest-sum pairs, ascending by sum."""
    if k < 0:
        raise ValueError("k must be non-negative")
    if k == 0 or not nums1 or not nums2:
        return []
    heap: list[tuple[int, int, int]] = [
        (nums1[i] + nums2[0], i, 0) for i in range(min(k, len(nums1)))
    ]
    heapq.heapify(heap)
    pairs: list[list[int]] = []
    while heap and len(pairs) < k:
        _, i, j = heapq.heappop(heap)
        pairs.append([nums1[i], nums2[j]])
        if j + 1 < len(nums2):
            heapq.heappush(heap, (nums1[i] + nums2[j + 1], i, j + 1))
    return pairs


if __name__ == "__main__":
    assert k_smallest_pairs([1, 7, 11], [2, 4, 6], 3) == [
        [1, 2], [1, 4], [1, 6]]
    assert k_smallest_pairs([1, 1, 2], [1, 2, 3], 2) == [[1, 1], [1, 1]]
    assert k_smallest_pairs([1, 2], [3], 3) == [[1, 3], [2, 3]]
    assert k_smallest_pairs([], [1], 1) == []
    assert k_smallest_pairs([1], [2], 0) == []
    print("find_k_pairs_with_smallest_sums: OK")
