"""
Problem: House Robber II
Houses are arranged in a circle, so the first and last houses are
adjacent. Robbing two adjacent houses triggers an alarm. Return the
maximum amount that can be taken.
Example: [2,3,2] -> 3; [1,2,3,1] -> 4; [1,2,3] -> 3

Approach: The circle only adds one constraint to the linear House
Robber problem: the first and last houses cannot both be taken. So
any optimal plan either excludes the last house or excludes the
first house. Solve the linear problem twice — once on nums[:-1]
and once on nums[1:] — and take the larger result. The linear solver
rolls two values forward: for each house, the best total either
skips it or takes it on top of the best from two houses back. A
single house is handled directly, since both slices would be empty.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from __future__ import annotations


def _rob_linear(nums: list[int]) -> int:
    """Maximum loot from a non-circular row of houses."""
    rob_prev = 0
    rob_curr = 0
    for value in nums:
        rob_prev, rob_curr = rob_curr, max(rob_curr, rob_prev + value)
    return rob_curr


def rob_circular(nums: list[int]) -> int:
    """Return the maximum loot without robbing adjacent houses,
    where the first and last houses are also adjacent."""
    if not nums:
        return 0
    if len(nums) == 1:
        return nums[0]
    return max(_rob_linear(nums[:-1]), _rob_linear(nums[1:]))


if __name__ == "__main__":
    assert rob_circular([2, 3, 2]) == 3
    assert rob_circular([1, 2, 3, 1]) == 4
    assert rob_circular([1, 2, 3]) == 3
    assert rob_circular([2, 7, 9, 3, 1]) == 11
    # Edge cases: empty input, single house, two houses
    assert rob_circular([]) == 0
    assert rob_circular([5]) == 5
    assert rob_circular([1, 2]) == 2
    assert rob_circular([2, 1]) == 2
    print("house_robber_ii: OK")
