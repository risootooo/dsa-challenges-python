"""
Problem: Coin Change II
Given coin denominations and an amount, return the number of
distinct combinations of coins (unlimited supply of each, order
does not matter) that sum to the amount.
Example: amount=5, coins=[1,2,5] -> 4
(5, 2+2+1, 2+1+1+1, 1+1+1+1+1);
amount=3, coins=[2] -> 0; amount=10, coins=[10] -> 1

Approach: Unbounded-knapsack counting DP. dp[a] is the number of
combinations summing to a, seeded with dp[0] = 1 (the empty
combination). The loop order is the whole trick: iterate coins in
the OUTER loop and amounts ascending in the inner loop, so each
coin is introduced once and combinations are built in a fixed coin
order — every multiset is counted exactly once. (Amounts outer,
coins inner would count permutations instead, which is
Combination Sum IV.) Ascending amounts allow unlimited reuse of
the current coin. Duplicate denominations are de-duplicated first
so a repeated coin value cannot double-count, and non-positive
denominations or a negative amount raise ValueError.

Time Complexity: O(amount * coins) — one pass per denomination
Space Complexity: O(amount) for the one-dimensional DP table
"""

from __future__ import annotations


def coin_change_ii(amount: int, coins: list[int]) -> int:
    """Return the number of coin combinations summing to ``amount``.

    Raises ValueError for a negative amount or a non-positive coin.
    """
    if amount < 0:
        raise ValueError("amount must be non-negative")
    for coin in coins:
        if coin <= 0:
            raise ValueError(f"coin denomination must be positive, got {coin}")

    dp = [0] * (amount + 1)
    dp[0] = 1
    for coin in set(coins):
        for total in range(coin, amount + 1):
            dp[total] += dp[total - coin]
    return dp[amount]


if __name__ == "__main__":
    assert coin_change_ii(5, [1, 2, 5]) == 4
    assert coin_change_ii(3, [2]) == 0
    assert coin_change_ii(10, [10]) == 1
    assert coin_change_ii(4, [1, 2, 3]) == 4  # 3+1, 2+2, 2+1+1, 1+1+1+1
    assert coin_change_ii(100, [1, 2, 5, 10, 20, 50, 100]) == 4563
    # Duplicate denominations must not double-count
    assert coin_change_ii(5, [1, 1, 2, 5, 5]) == 4
    # Edge cases: zero amount (one empty combination), no coins
    assert coin_change_ii(0, [1, 2, 5]) == 1
    assert coin_change_ii(0, []) == 1
    assert coin_change_ii(5, []) == 0
    assert coin_change_ii(1, [1]) == 1
    # No-solution inputs: negative amount, non-positive coin
    for bad_amount, bad_coins in [(-1, [1]), (5, [0]), (5, [1, -2])]:
        try:
            coin_change_ii(bad_amount, bad_coins)
        except ValueError:
            pass
        else:
            raise AssertionError(
                f"expected ValueError for {bad_amount}, {bad_coins}"
            )
    print("coin_change_ii: OK")
