"""
Problem: Best Time to Buy and Sell Stock with Cooldown
Given daily prices, maximise profit with unlimited transactions,
holding at most one share, and a one-day cooldown after each sale
(no buying the day after selling).

Example: prices=[1,2,3,0,2] -> 3 (buy 1 sell 2, cooldown, buy 0 sell 2)

Approach: Three-state DP rolled forward day by day. hold = best
profit while holding a share; sold = best profit having sold today
(so tomorrow is cooldown); rest = best profit free to buy. Each
day transitions from yesterday's states only, which is exactly what
enforces the cooldown: buying today must come from yesterday's
rest, never from yesterday's sold.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from __future__ import annotations


def max_profit_cooldown(prices: list[int]) -> int:
    """Maximum profit with a one-day cooldown after each sale."""
    if any(price < 0 for price in prices):
        raise ValueError("prices must be non-negative")
    hold = float("-inf")  # holding a share
    sold = 0               # sold today; tomorrow is cooldown
    rest = 0               # free to buy today
    for price in prices:
        hold, sold, rest = (
            max(hold, rest - price),
            hold + price if hold != float("-inf") else float("-inf"),
            max(rest, sold),
        )
    return int(max(sold, rest))


if __name__ == "__main__":
    assert max_profit_cooldown([1, 2, 3, 0, 2]) == 3
    assert max_profit_cooldown([1]) == 0
    assert max_profit_cooldown([]) == 0
    assert max_profit_cooldown([5, 4, 3, 2, 1]) == 0
    assert max_profit_cooldown([1, 2, 4]) == 3
    print("best_time_to_buy_and_sell_stock_with_cooldown: OK")
