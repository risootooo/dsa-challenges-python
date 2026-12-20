"""
Problem: Subarray Sum Equals K
Given an integer array nums (values may be negative) and an integer
k, return the number of contiguous subarrays whose elements sum to
exactly k.
Example: nums = [1,1,1], k = 2 -> 2; nums = [1,2,3], k = 3 -> 2;
nums = [1,-1,0], k = 0 -> 3

Approach: Prefix sums turn a subarray sum into a difference: the
subarray (i, j] sums to k exactly when prefix[j] - prefix[i] = k,
i.e. when an earlier prefix equal to prefix[j] - k exists. One
left-to-right pass maintains a frequency map of every prefix sum
seen so far (seeded with {0: 1} for subarrays starting at index 0);
at each position, every earlier occurrence of prefix - k closes a
distinct subarray ending here, so its count is added to the answer
before the current prefix is recorded. Negative values are why a
sliding window cannot work here — the window sum is not monotonic
— while the prefix-frequency map makes no sign assumption.

Time Complexity: O(n) — one pass with O(1) hash-map operations
Space Complexity: O(n) for the prefix-sum frequencies
"""

from __future__ import annotations

from collections import Counter


def subarray_sum(nums: list[int], k: int) -> int:
    """Return the number of contiguous subarrays summing to ``k``."""
    frequencies: Counter[int] = Counter({0: 1})
    prefix = 0
    count = 0
    for value in nums:
        prefix += value
        count += frequencies[prefix - k]
        frequencies[prefix] += 1
    return count


if __name__ == "__main__":
    assert subarray_sum([1, 1, 1], 2) == 2
    assert subarray_sum([1, 2, 3], 3) == 2
    assert subarray_sum([1, -1, 0], 0) == 3
    assert subarray_sum([3, 4, 7, 2, -3, 1, 4, 2], 7) == 4
    # Edge cases: empty array, single element hit and miss
    assert subarray_sum([], 0) == 0
    assert subarray_sum([5], 5) == 1
    assert subarray_sum([5], 4) == 0
    assert subarray_sum([0, 0, 0], 0) == 6  # every subarray qualifies
    # No-solution case: no subarray reaches k
    assert subarray_sum([1, 2, 3], 100) == 0
    assert subarray_sum([-1, -2, -3], 1) == 0
    print("subarray_sum_equals_k: OK")
