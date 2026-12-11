"""
Problem: Palindrome Partitioning
Given a string s, partition it so that every substring of the
partition is a palindrome. Return all possible palindrome
partitionings of s.
Example: "aab" -> [["a","a","b"],["aa","b"]]; "a" -> [["a"]];
"abba" -> [["a","b","b","a"],["a","bb","a"],["abba"]]

Approach: Depth-first backtracking over a start index. From the
current start, try every end position; when s[start:end+1] reads the
same forwards and backwards, take it as the next piece and recurse on
the remainder, then undo the choice. Reaching the end of the string
records a copy of the current partition. Palindrome checks use a
two-pointer scan of the candidate slice, so no table is built; each
check costs O(length of the piece). The input string is never mutated
(strings are immutable in Python anyway), and partitions are returned
in order of increasing first-piece length.

Time Complexity: O(n * 2^n) — up to 2^n partitions, each copied in O(n)
Space Complexity: O(n) recursion depth, excluding the output
"""

from __future__ import annotations


def _is_palindrome(s: str, lo: int, hi: int) -> bool:
    """Return True when the slice ``s[lo:hi + 1]`` is a palindrome."""
    while lo < hi:
        if s[lo] != s[hi]:
            return False
        lo += 1
        hi -= 1
    return True


def partition(s: str) -> list[list[str]]:
    """Return every partition of ``s`` into palindromic pieces."""
    results: list[list[str]] = []
    current: list[str] = []

    def backtrack(start: int) -> None:
        if start == len(s):
            results.append(list(current))
            return
        for end in range(start, len(s)):
            if _is_palindrome(s, start, end):
                current.append(s[start:end + 1])
                backtrack(end + 1)
                current.pop()

    backtrack(0)
    return results


if __name__ == "__main__":
    assert partition("aab") == [["a", "a", "b"], ["aa", "b"]]
    assert partition("a") == [["a"]]
    assert partition("abba") == [["a", "b", "b", "a"], ["a", "bb", "a"], ["abba"]]
    assert partition("aaa") == [
        ["a", "a", "a"], ["a", "aa"], ["aa", "a"], ["aaa"],
    ]
    # No multi-character palindrome: only the all-singletons partition
    assert partition("abc") == [["a", "b", "c"]]
    # Edge cases: empty string has one (empty) partition, single char
    assert partition("") == [[]]
    assert partition("x") == [["x"]]
    # Every returned piece of every partition must be a palindrome
    for part in partition("racecar"):
        assert all(piece == piece[::-1] for piece in part)
        assert "".join(part) == "racecar"
    print("palindrome_partitioning: OK")
