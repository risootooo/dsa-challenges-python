"""
Problem: Top K Frequent Words
Given a list of words and an integer k, return the k most frequent
words sorted by frequency descending, breaking ties by
lexicographic order ascending.
Example: ["i","love","leetcode","i","love","coding"], k=2
-> ["i", "love"]
         ["the","day","is","sunny","the","the","the","sunny",
          "is","is"], k=4 -> ["the", "is", "sunny", "day"]

Approach: Count frequencies, then keep a bounded min-heap of size
k keyed by (frequency, reversed word) so the heap top is always
the weakest keeper: lowest frequency, and among equal frequencies
the lexicographically largest word. A custom wrapper reverses the
string comparison, since Python cannot negate a string. Sorting
the k survivors at the end gives the required order.

Time Complexity: O(n log k)
Space Complexity: O(n) for the counts, O(k) for the heap
"""

from __future__ import annotations

import heapq
from collections import Counter
from functools import total_ordering


@total_ordering
class _ReversedStr:
    """String wrapper with inverted ordering for heap tie-breaking."""

    def __init__(self, value: str) -> None:
        self.value = value

    def __lt__(self, other: "_ReversedStr") -> bool:
        return self.value > other.value

    def __eq__(self, other: object) -> bool:
        return isinstance(other, _ReversedStr) and self.value == other.value


def top_k_frequent(words: list[str], k: int) -> list[str]:
    """Return the k most frequent words, ties broken lexicographically."""
    if k < 0:
        raise ValueError("k must be non-negative")
    if k == 0 or not words:
        return []
    counts = Counter(words)
    heap: list[tuple[int, _ReversedStr, str]] = []
    for word, freq in counts.items():
        heapq.heappush(heap, (freq, _ReversedStr(word), word))
        if len(heap) > k:
            heapq.heappop(heap)
    survivors = [(freq, word) for freq, _, word in heap]
    survivors.sort(key=lambda item: (-item[0], item[1]))
    return [word for _, word in survivors]


if __name__ == "__main__":
    assert top_k_frequent(
        ["i", "love", "leetcode", "i", "love", "coding"], 2
    ) == ["i", "love"]
    assert top_k_frequent(
        ["the", "day", "is", "sunny", "the", "the", "the", "sunny", "is", "is"], 4
    ) == ["the", "is", "sunny", "day"]
    assert top_k_frequent([], 2) == []
    assert top_k_frequent(["a"], 1) == ["a"]
    assert top_k_frequent(["b", "a", "b", "a", "c"], 3) == ["a", "b", "c"]
    assert top_k_frequent(["x", "y"], 5) == ["x", "y"]  # k > distinct
    print("top_k_frequent_words: OK")
