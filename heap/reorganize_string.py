"""
Problem: Reorganize String
Given a string s, rearrange its characters so that no two adjacent
characters are the same. Return any such rearrangement, or "" if it
is impossible.

Example: s = "aab" -> "aba"; s = "aaab" -> "" (a must touch itself)

Approach: Greedy with a max-heap of remaining counts. Each step
places the most frequent remaining character that differs from the
previous one: pop the top, and if it matches the previous character,
temporarily hold it aside and place the runner-up instead. Placing
the most frequent available character first is what keeps a dominant
character from being stranded at the end with only itself left. If
the heap holds only the previous character, no arrangement exists.
Counts are negated because Python's heapq is a min-heap; the
character itself breaks ties deterministically.

Time Complexity: O(n log k), where k is the number of distinct chars
Space Complexity: O(k)
"""

from __future__ import annotations

import heapq
from collections import Counter


def reorganize_string(s: str) -> str:
    """Return a rearrangement of ``s`` with no equal neighbours, or ""."""
    if len(s) < 2:
        return s
    heap: list[tuple[int, str]] = [
        (-count, char) for char, count in Counter(s).items()
    ]
    heapq.heapify(heap)
    result: list[str] = []
    previous = ""
    while heap:
        neg_count, char = heapq.heappop(heap)
        if char == previous:
            if not heap:
                return ""
            second_count, second_char = heapq.heappop(heap)
            heapq.heappush(heap, (neg_count, char))
            neg_count, char = second_count, second_char
        result.append(char)
        previous = char
        if neg_count + 1 < 0:
            heapq.heappush(heap, (neg_count + 1, char))
    return "".join(result)


if __name__ == "__main__":
    assert reorganize_string("aab") == "aba"
    assert reorganize_string("aaab") == ""
    assert reorganize_string("") == ""
    assert reorganize_string("a") == "a"
    assert reorganize_string("aa") == ""
    out = reorganize_string("aabbcc")
    assert sorted(out) == list("aabbcc")
    assert all(out[i] != out[i + 1] for i in range(len(out) - 1))
    print("reorganize_string: OK")
