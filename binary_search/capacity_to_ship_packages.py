"""
Problem: Capacity To Ship Packages Within D Days
Packages must ship in order; each day the ship carries a prefix of
the remaining packages up to its capacity. Return the least
capacity that ships everything within the given number of days.

Example: weights=[1,2,3,4,5,6,7,8,9,10], days=5 -> 15

Approach: Binary search on the answer. Feasibility is monotone:
if a capacity ships in time, every larger capacity does too. The
search range is [max(weights), sum(weights)] — below the heaviest
package nothing moves, and the total always ships in one day. Each
feasibility check greedily packs days in order.

Time Complexity: O(n log(sum(weights)))
Space Complexity: O(1) extra
"""

from __future__ import annotations


def ship_within_days(weights: list[int], days: int) -> int:
    """Least ship capacity that delivers all packages in time."""
    if days <= 0:
        raise ValueError("days must be positive")
    if any(w <= 0 for w in weights):
        raise ValueError("weights must be positive")
    if not weights:
        return 0

    def feasible(capacity: int) -> bool:
        used = 1
        load = 0
        for weight in weights:
            if load + weight > capacity:
                used += 1
                load = 0
            load += weight
        return used <= days

    low, high = max(weights), sum(weights)
    while low < high:
        mid = (low + high) // 2
        if feasible(mid):
            high = mid
        else:
            low = mid + 1
    return low


if __name__ == "__main__":
    assert ship_within_days([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 15
    assert ship_within_days([3, 2, 2, 4, 1, 4], 3) == 6
    assert ship_within_days([1, 2, 3, 1, 1], 4) == 3
    assert ship_within_days([], 3) == 0
    assert ship_within_days([10], 1) == 10
    print("capacity_to_ship_packages: OK")
