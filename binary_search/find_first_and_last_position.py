"""
Problem: Find First and Last Position of Element in Sorted Array
Given a list of integers sorted in non-decreasing order, find the
starting and ending position of a given target value. If the target
is not found, return [-1, -1].
Example: nums=[5,7,7,8,8,10], target=8 -> [3, 4]
         nums=[5,7,7,8,8,10], target=6 -> [-1, -1]
         nums=[], target=0 -> [-1, -1]

Approach: Two binary searches, one biased left and one biased right.
The left search records a match and keeps searching the left half
for an earlier occurrence; the right search records a match and
keeps searching the right half for a later one. Each search halves
the interval, so the whole run stays logarithmic even when every
element equals the target (where expanding outward from one match
would degrade to linear).

Time Complexity: O(log n) — two binary searches
Space Complexity: O(1)
"""

from __future__ import annotations


def search_range(nums: list[int], target: int) -> list[int]:
    """Return [first, last] indices of target in sorted nums.

    Returns [-1, -1] when target is absent (including empty input).
    The input is not mutated.
    """

    def find_first() -> int:
        lo, hi, found = 0, len(nums) - 1, -1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                found = mid
                hi = mid - 1  # an earlier match may still exist
            elif nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid - 1
        return found

    def find_last() -> int:
        lo, hi, found = 0, len(nums) - 1, -1
        while lo <= hi:
            mid = (lo + hi) // 2
            if nums[mid] == target:
                found = mid
                lo = mid + 1  # a later match may still exist
            elif nums[mid] < target:
                lo = mid + 1
            else:
                hi = mid - 1
        return found

    return [find_first(), find_last()]


if __name__ == "__main__":
    assert search_range([5, 7, 7, 8, 8, 10], 8) == [3, 4]
    assert search_range([5, 7, 7, 8, 8, 10], 5) == [0, 0]
    assert search_range([5, 7, 7, 8, 8, 10], 10) == [5, 5]
    # Every element matches: still logarithmic, full span returned
    assert search_range([2, 2, 2, 2], 2) == [0, 3]
    # Negative values and duplicates at both ends
    assert search_range([-3, -1, -1, 0, 4], -1) == [1, 2]
    # Edge cases: empty, single hit, single miss
    assert search_range([], 0) == [-1, -1]
    assert search_range([1], 1) == [0, 0]
    assert search_range([1], 2) == [-1, -1]
    # No-solution: target between values, below all, above all
    assert search_range([5, 7, 7, 8, 8, 10], 6) == [-1, -1]
    assert search_range([5, 7, 7], 1) == [-1, -1]
    assert search_range([5, 7, 7], 99) == [-1, -1]
    print("find_first_and_last_position: OK")
