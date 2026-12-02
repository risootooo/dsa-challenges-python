"""
Problem: Maximum Product Subarray
Given an integer array nums, find the contiguous subarray with the
largest product and return that product.
Example: [2,3,-2,4] -> 6 (the subarray [2,3]); [-2,0,-1] -> 0

Approach: Track two running values over the prefix ending at each
position: the largest product and the smallest (most negative)
product. A negative factor swaps their roles, so the new maximum is
the best of the element alone, the element times the previous
maximum, and the element times the previous minimum; the new
minimum is the worst of the same three. A zero resets both runs
naturally because the element alone (0) beats any stale product.
The answer is the largest maximum seen at any position.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from __future__ import annotations


def max_product(nums: list[int]) -> int:
    """Return the largest product of any contiguous subarray."""
    if not nums:
        return 0
    best = nums[0]
    current_max = nums[0]
    current_min = nums[0]
    for value in nums[1:]:
        candidates = (value, current_max * value, current_min * value)
        current_max = max(candidates)
        current_min = min(candidates)
        best = max(best, current_max)
    return best


if __name__ == "__main__":
    assert max_product([2, 3, -2, 4]) == 6
    assert max_product([-2, 0, -1]) == 0
    assert max_product([-2, 3, -4]) == 24
    assert max_product([2, -5, -2, -4, 3]) == 24
    # Edge cases: empty input, single element, all zeros, all negatives
    assert max_product([]) == 0
    assert max_product([5]) == 5
    assert max_product([-5]) == -5
    assert max_product([0, 0, 0]) == 0
    assert max_product([-2, -3]) == 6
    assert max_product([-2]) == -2
    print("maximum_product_subarray: OK")
