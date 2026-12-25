"""
Problem: Maximum XOR of Two Numbers in an Array
Given an integer array nums, return the maximum result of
nums[i] XOR nums[j] where 0 <= i <= j < len(nums).

Example: nums = [3, 10, 5, 25, 2, 8] -> 28 (5 XOR 25)

Approach: Insert every number into a binary trie, most significant
bit first (bit 30 down to 0 covers values up to 2**31 - 1). For each
number, walk the trie preferring the child with the opposite bit at
every level: that sets the current XOR bit to 1, and a higher set bit
outweighs all lower bits combined, so the greedy choice is optimal.
If the opposite child is missing, take the same-bit child and the
XOR bit stays 0.

Time Complexity: O(n * B), where B = 31 bits
Space Complexity: O(n * B)
"""

from __future__ import annotations

_MAX_BIT = 30  # values are non-negative and below 2**31


class _TrieNode:
    __slots__ = ("children",)

    def __init__(self) -> None:
        self.children: dict[int, _TrieNode] = {}


def find_maximum_xor(nums: list[int]) -> int:
    """Return the largest XOR of any pair in ``nums`` (0 if empty)."""
    if len(nums) < 2:
        return 0
    root = _TrieNode()
    for num in nums:
        node = root
        for bit in range(_MAX_BIT, -1, -1):
            b = (num >> bit) & 1
            node = node.children.setdefault(b, _TrieNode())

    best = 0
    for num in nums:
        node = root
        current = 0
        for bit in range(_MAX_BIT, -1, -1):
            b = (num >> bit) & 1
            wanted = 1 - b
            if wanted in node.children:
                current |= 1 << bit
                node = node.children[wanted]
            else:
                node = node.children[b]
        best = max(best, current)
    return best


if __name__ == "__main__":
    assert find_maximum_xor([3, 10, 5, 25, 2, 8]) == 28
    assert find_maximum_xor([14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70]) == 127
    assert find_maximum_xor([0]) == 0
    assert find_maximum_xor([]) == 0
    assert find_maximum_xor([8, 10, 2]) == 10
    assert find_maximum_xor([5, 5]) == 0
    print("maximum_xor_of_two_numbers: OK")
