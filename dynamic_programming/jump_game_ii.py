"""
Problem: Jump Game II
Given a 0-indexed array nums of length n, initially positioned at
nums[0], where each element nums[i] is the maximum jump length from
index i, return the minimum number of jumps to reach nums[n - 1].
The test cases are generated so the end can be reached; an
unreachable end returns -1 here so the function is total.
Example: [2,3,1,1,4] -> 2 (jump 0->1, then 1->4); [2,3,0,1,4] -> 2

Approach: Greedy level expansion, equivalent to BFS over indices.
Maintain the furthest index reachable with the jumps used so far
(current_end) and the furthest reachable with one more jump
(farthest). Scanning left to right, when the scan reaches
current_end the current level is exhausted: spend one more jump,
promote farthest to the new current_end, and stop early once it
covers the last index. If farthest never advances past the scan
position, the end is unreachable.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from __future__ import annotations


def jump(nums: list[int]) -> int:
    """Return the minimum number of jumps to reach the last index."""
    if not nums:
        return -1
    if len(nums) == 1:
        return 0
    jumps = 0
    current_end = 0
    farthest = 0
    for i in range(len(nums) - 1):
        if i > farthest:
            return -1
        farthest = max(farthest, i + nums[i])
        if i == current_end:
            jumps += 1
            current_end = farthest
            if current_end >= len(nums) - 1:
                break
    return jumps if current_end >= len(nums) - 1 else -1


if __name__ == "__main__":
    assert jump([2, 3, 1, 1, 4]) == 2
    assert jump([2, 3, 0, 1, 4]) == 2
    assert jump([1, 1, 1, 1]) == 3
    assert jump([5, 0, 0, 0, 0]) == 1
    # Unreachable: a zero traps the scan before the last index
    assert jump([3, 2, 1, 0, 4]) == -1
    assert jump([0, 1]) == -1
    # Edge cases: empty input, single element
    assert jump([]) == -1
    assert jump([0]) == 0
    assert jump([7]) == 0
    print("jump_game_ii: OK")
