"""
Problem: Max Consecutive Ones III
Given a binary array and an integer k, return the maximum number
of consecutive 1s achievable by flipping at most k zeros.

Example: nums=[1,1,1,0,0,0,1,1,1,1,0], k=2 -> 6

Approach: Sliding window holding at most k zeros. Expand the right
edge; whenever the window contains more than k zeros, shrink from
the left until it is feasible again. The window is always the
longest feasible segment ending at the right edge, so tracking its
maximum length gives the answer in one pass.

Time Complexity: O(n)
Space Complexity: O(1) extra
"""

from __future__ import annotations


def longest_ones(nums: list[int], k: int) -> int:
    """Longest run of 1s after flipping at most k zeros."""
    if k < 0:
        raise ValueError("k must be non-negative")
    if any(n not in (0, 1) for n in nums):
        raise ValueError("nums must be binary")
    left = 0
    zeros = 0
    best = 0
    for right, value in enumerate(nums):
        if value == 0:
            zeros += 1
        while zeros > k:
            if nums[left] == 0:
                zeros -= 1
            left += 1
        best = max(best, right - left + 1)
    return best


if __name__ == "__main__":
    assert longest_ones([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2) == 6
    assert longest_ones(
        [0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1], 3) == 10
    assert longest_ones([], 2) == 0
    assert longest_ones([0, 0, 0], 0) == 0
    assert longest_ones([0, 0, 0], 5) == 3
    print("max_consecutive_ones_iii: OK")
