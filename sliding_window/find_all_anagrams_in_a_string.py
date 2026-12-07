"""
Problem: Find All Anagrams in a String
Given strings s and p, return the start indices of every substring of s
that is an anagram of p, in increasing order.
Example: s = "cbaebabacd", p = "abc" -> [0, 6] ("cba" and "bac")
         s = "abab", p = "ab" -> [0, 1, 2] (overlapping windows count)

Approach: Sliding window of fixed length len(p) over s. Count the
characters p needs and keep the counts of the current window; a window
is an anagram when every character count agrees. Slide one character at
a time, adding the character entering on the right and removing the one
leaving on the left, and track how many distinct characters currently
match their required count so each slide is O(1). An empty p, or a p
longer than s, has no matching window.

Time Complexity: O(n), where n is len(s)
Space Complexity: O(k), where k is the number of distinct characters
"""

from __future__ import annotations

from collections import Counter


def find_anagrams(s: str, p: str) -> list[int]:
    """Start indices of every substring of ``s`` that is an anagram of ``p``."""
    if not p or len(p) > len(s):
        return []
    need = Counter(p)
    window: Counter[str] = Counter()
    matched = 0
    starts: list[int] = []

    def add(char: str) -> None:
        nonlocal matched
        if char not in need:
            return
        if window[char] == need[char]:
            matched -= 1
        window[char] += 1
        if window[char] == need[char]:
            matched += 1

    def remove(char: str) -> None:
        nonlocal matched
        if char not in need:
            return
        if window[char] == need[char]:
            matched -= 1
        window[char] -= 1
        if window[char] == need[char]:
            matched += 1

    for index, char in enumerate(s):
        add(char)
        if index >= len(p):
            remove(s[index - len(p)])
        if index >= len(p) - 1 and matched == len(need):
            starts.append(index - len(p) + 1)
    return starts


if __name__ == "__main__":
    assert find_anagrams("cbaebabacd", "abc") == [0, 6]
    assert find_anagrams("abab", "ab") == [0, 1, 2]
    assert find_anagrams("baa", "aa") == [1]
    assert find_anagrams("abc", "def") == []
    # Edge cases: empty strings, single character, pattern longer than text
    assert find_anagrams("", "a") == []
    assert find_anagrams("abc", "") == []
    assert find_anagrams("", "") == []
    assert find_anagrams("a", "a") == [0]
    assert find_anagrams("a", "b") == []
    assert find_anagrams("ab", "abc") == []
    print("find_all_anagrams_in_a_string: OK")
