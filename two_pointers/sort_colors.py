"""
Problem: Sort Colors
Given an array nums with n objects coloured red, white or blue
(represented by 0, 1 and 2), sort them in place so that objects of
the same colour are adjacent, in the order red, white, blue.
Example: [2,0,2,1,1,0] -> [0,0,1,1,2,2]; [2,0,1] -> [0,1,2]

Approach: Dutch national flag — three pointers in one pass. ``low``
marks the end of the finished 0-region, ``high`` the start of the
finished 2-region, and ``mid`` scans the unexamined middle. A 0 at
``mid`` swaps into ``low`` (both advance, the value swapped back is
already examined); a 2 swaps into ``high`` (only ``high`` retreats,
because the value swapped back is unexamined); a 1 just advances
``mid``. The invariant — everything left of ``low`` is 0, everything
right of ``high`` is 2, everything between ``low`` and ``mid`` is 1 —
guarantees a single linear pass with no counting array. Values
outside {0, 1, 2} raise ValueError rather than being silently
mis-sorted; note the array may be partially rearranged before such
a value is reached.

Time Complexity: O(n) — each element is examined at most once
Space Complexity: O(1) — three indices, sorted in place
"""

from __future__ import annotations


def sort_colors(nums: list[int]) -> list[int]:
    """Sort 0s, 1s and 2s in place; also return the list for chaining.

    Raises ValueError if any value is outside {0, 1, 2}.
    """
    low = mid = 0
    high = len(nums) - 1
    while mid <= high:
        value = nums[mid]
        if value == 0:
            nums[low], nums[mid] = nums[mid], nums[low]
            low += 1
            mid += 1
        elif value == 1:
            mid += 1
        elif value == 2:
            nums[mid], nums[high] = nums[high], nums[mid]
            high -= 1
        else:
            raise ValueError(f"expected 0, 1 or 2, got {value!r}")
    return nums


if __name__ == "__main__":
    assert sort_colors([2, 0, 2, 1, 1, 0]) == [0, 0, 1, 1, 2, 2]
    assert sort_colors([2, 0, 1]) == [0, 1, 2]
    assert sort_colors([0]) == [0]
    assert sort_colors([1, 1, 1]) == [1, 1, 1]
    assert sort_colors([2, 2, 0, 0]) == [0, 0, 2, 2]
    # Edge cases: empty array, single elements
    assert sort_colors([]) == []
    assert sort_colors([2]) == [2]
    # In place: the same list object is sorted
    data = [1, 2, 0]
    assert sort_colors(data) is data and data == [0, 1, 2]
    # No-solution input: a value outside {0, 1, 2}
    try:
        sort_colors([0, 3, 1])
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for value 3")
    print("sort_colors: OK")
