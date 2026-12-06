"""
Problem: Partition Labels
A string s of lowercase English letters is to be partitioned into as
many parts as possible so that each letter appears in at most one part.
Return the sizes of the parts, in order.
Example: "ababcbacadefegdehijhklij" -> [9, 7, 8]; "eccbbbbdec" -> [10]

Approach: Greedy last-occurrence expansion. First record the last index
at which each letter occurs. Then scan left to right, extending the
current part's end to the furthest last-occurrence of any letter seen
inside it. When the scan index reaches that end, no letter in the part
appears later, so the part can be closed and a new one started.

Time Complexity: O(n)
Space Complexity: O(1) extra (at most 26 last-occurrence entries)
"""

from __future__ import annotations


def partition_labels(s: str) -> list[int]:
    """Sizes of the finest partition keeping each letter in one part."""
    last = {ch: i for i, ch in enumerate(s)}
    sizes: list[int] = []
    start = 0
    end = 0
    for i, ch in enumerate(s):
        end = max(end, last[ch])
        if i == end:
            sizes.append(i - start + 1)
            start = i + 1
    return sizes


if __name__ == "__main__":
    assert partition_labels("ababcbacadefegdehijhklij") == [9, 7, 8]
    assert partition_labels("eccbbbbdec") == [10]
    assert partition_labels("abc") == [1, 1, 1]
    assert partition_labels("aaaa") == [4]
    assert partition_labels("abac") == [3, 1]
    assert partition_labels("a") == [1]
    assert partition_labels("") == []
    print("partition_labels: OK")
