"""
Problem: Find the Duplicate Number
Given an array nums of n + 1 integers where each integer lies in
[1, n] inclusive, exactly one value repeats (possibly more than
once). Find that repeated value without modifying the array and
using only constant extra space.

Example: nums = [1,3,4,2,2] -> 2; nums = [3,1,3,4,2] -> 3

Approach: Read the array as a linked list where index i points to
index nums[i]. Because there are n + 1 entries but only n possible
values, two indices point at the same node, so following pointers
from index 0 (which no value points back to, since values are >= 1)
must eventually enter a cycle — and the cycle's entry point is
exactly the duplicated value. Floyd's tortoise-and-hare finds a
meeting point inside the cycle in phase one; resetting one pointer
to index 0 and advancing both one step at a time makes them meet
at the cycle entry in phase two, because the distance from the
start to the entry equals the distance from the meeting point
around the cycle back to the entry.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from __future__ import annotations


def find_duplicate(nums: list[int]) -> int:
    """Return the one repeated value in ``nums`` (values in [1, n])."""
    if len(nums) < 2:
        raise ValueError("need at least 2 elements for a duplicate")
    # Phase 1: find a meeting point inside the cycle.
    slow = fast = nums[0]
    while True:
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    # Phase 2: walk from the start and the meeting point in lockstep;
    # they meet at the cycle entry, i.e. the duplicated value.
    slow = nums[0]
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow


if __name__ == "__main__":
    assert find_duplicate([1, 3, 4, 2, 2]) == 2
    assert find_duplicate([3, 1, 3, 4, 2]) == 3
    assert find_duplicate([1, 1]) == 1
    assert find_duplicate([2, 2, 2, 2, 2]) == 2
    print("find_duplicate: OK")
