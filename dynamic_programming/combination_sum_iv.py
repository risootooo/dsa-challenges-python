"""
Problem: Combination Sum IV
Given an array of distinct positive integers nums and a target,
return the number of possible combinations that add up to target.
Sequences that differ only in order count as different
combinations, and each number may be reused unlimited times.
Example: nums=[1,2,3], target=4 -> 7
(1,1,1,1), (1,1,2), (1,2,1), (1,3), (2,1,1), (2,2), (3,1)

Approach: Order matters, so this is counting sequences, not subsets
— the loop order is the whole trick. dp[t] = number of sequences
summing to t. Iterate the total t from 1 up to target in the OUTER
loop and try every num as the last element: dp[t] += dp[t - num].
Because each total is built from every possible final element,
(1,2) and (2,1) are reached through different last elements and
counted separately. (Swapping the loops — num outer — would count
each multiset once, which is the coin-change-combinations problem
instead.) dp[0] = 1 seeds the empty sequence. A target no sequence
reaches naturally yields 0; non-positive nums would make the count
infinite or meaningless, so they raise ValueError, as does a
negative target.

Time Complexity: O(target · len(nums))
Space Complexity: O(target) for the dp table
"""

from __future__ import annotations


def combination_sum4(nums: list[int], target: int) -> int:
    """Return the number of ordered sequences from ``nums`` summing
    to ``target`` (unlimited reuse).

    Raises ValueError for a negative target or non-positive values
    in ``nums``.
    """
    if target < 0:
        raise ValueError("target must be non-negative")
    if any(num <= 0 for num in nums):
        raise ValueError("nums must contain only positive integers")
    dp = [0] * (target + 1)
    dp[0] = 1
    for total in range(1, target + 1):
        for num in nums:
            if num <= total:
                dp[total] += dp[total - num]
    return dp[target]


if __name__ == "__main__":
    assert combination_sum4([1, 2, 3], 4) == 7
    assert combination_sum4([9], 3) == 0
    assert combination_sum4([1, 2], 3) == 3  # 111, 12, 21
    assert combination_sum4([2], 4) == 1    # 2+2 only
    # Edge cases: empty nums, zero target (the empty sequence)
    assert combination_sum4([], 5) == 0
    assert combination_sum4([1, 2, 3], 0) == 1
    assert combination_sum4([], 0) == 1
    # No-solution inputs: negative target, non-positive values
    for bad_nums, bad_target in [([1], -1), ([0, 1], 3), ([-2], 4)]:
        try:
            combination_sum4(bad_nums, bad_target)
        except ValueError:
            pass
        else:
            raise AssertionError(
                f"expected ValueError for {bad_nums}, target={bad_target}"
            )
    print("combination_sum_iv: OK")
