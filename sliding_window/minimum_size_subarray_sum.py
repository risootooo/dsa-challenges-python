"""
Problem: Minimum Size Subarray Sum
Given an array of positive integers and a target, return the
minimal length of a contiguous subarray whose sum is at least
the target. Return 0 if no such subarray exists.

Example: target=7, nums=[2,3,1,2,4,3] -> 2 ([4,3])

Approach: Sliding window. Positivity makes the window sum
monotonic in both pointers, so expand the right edge one step at
a time and, while the window sum reaches the target, record its
length and shrink from the left. Each index enters and leaves the
window once. Negative values would break monotonicity, so they
are rejected explicitly rather than silently mis-answered.

Time Complexity: O(n)
Space Complexity: O(1) extra
"""

from __future__ import annotations


def min_sub_array_len(target: int, nums: list[int]) -> int:
    """Minimal length of a subarray summing to at least target."""
    if any(n <= 0 for n in nums):
        raise ValueError("nums must contain positive integers only")
    if target <= 0:
        return 1 if nums else 0
    best = len(nums) + 1
    left = 0
    window_sum = 0
    for right, value in enumerate(nums):
        window_sum += value
        while window_sum >= target:
            best = min(best, right - left + 1)
            window_sum -= nums[left]
            left += 1
    return best if best <= len(nums) else 0


if __name__ == "__main__":
    assert min_sub_array_len(7, [2, 3, 1, 2, 4, 3]) == 2
    assert min_sub_array_len(4, [1, 4, 4]) == 1
    assert min_sub_array_len(11, [1, 1, 1, 1, 1, 1, 1, 1]) == 0
    assert min_sub_array_len(5, []) == 0
    assert min_sub_array_len(5, [5]) == 1
    print("minimum_size_subarray_sum: OK")
