"""
Problem: Burst Balloons
You are given n balloons, each painted with a number in nums. Bursting
balloon i earns nums[i-1] * nums[i] * nums[i+1] coins, where a missing
neighbour counts as 1; after bursting, its neighbours become adjacent.
Return the maximum coins obtainable by bursting every balloon.

Example: nums = [3, 1, 5, 8] -> 167
         nums = [1, 5] -> 10

Approach: Interval DP, thinking in reverse. Instead of choosing which
balloon to burst first (which changes every neighbour), choose which
balloon in an open interval (left, right) is burst LAST: at that moment
its only neighbours are the boundary balloons left and right, which are
still intact, so its reward is nums[left] * nums[k] * nums[right] and
the two sub-intervals (left, k) and (k, right) are independent. Padding
nums with 1 on both ends models the missing neighbours. Filling
intervals by increasing length guarantees subproblems are solved first.

Time Complexity: O(n^3)
Space Complexity: O(n^2)
"""

from __future__ import annotations


def max_coins(nums: list[int]) -> int:
    """Return the maximum coins from bursting every balloon."""
    if not nums:
        return 0
    padded = [1, *nums, 1]
    n = len(padded)
    # dp[left][right] = best coins from bursting balloons strictly
    # between boundary indices left and right (boundaries stay intact).
    dp = [[0] * n for _ in range(n)]
    for length in range(2, n):  # distance between boundaries
        for left in range(n - length):
            right = left + length
            best = 0
            for k in range(left + 1, right):
                coins = (padded[left] * padded[k] * padded[right]
                         + dp[left][k] + dp[k][right])
                if coins > best:
                    best = coins
            dp[left][right] = best
    return dp[0][n - 1]


if __name__ == "__main__":
    assert max_coins([3, 1, 5, 8]) == 167
    assert max_coins([1, 5]) == 10
    assert max_coins([5]) == 5
    assert max_coins([]) == 0
    assert max_coins([1, 1, 1]) == 3
    print("max_coins: OK")
