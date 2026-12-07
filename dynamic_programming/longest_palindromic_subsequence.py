"""
Problem: Longest Palindromic Subsequence
Given a string s, return the length of the longest subsequence of s
that is a palindrome. A subsequence keeps the relative order of its
characters but need not be contiguous.
Example: "bbbab" -> 4 ("bbbb"); "cbbd" -> 2 ("bb"); "abc" -> 1

Approach: Dynamic programming over intervals. dp over the substring
s[i..j]: if the ends match, they can both join an optimal palindrome
for the inside, giving 2 + solve(i+1, j-1); otherwise drop one end and
take the better of solve(i+1, j) and solve(i, j-1). Fill intervals by
increasing length and keep only the previous length's row, since the
recurrence for length L reads lengths L-1 and L-2 only. A single
character is a palindrome of length 1 and the empty string has length 0.

Time Complexity: O(n^2)
Space Complexity: O(n)
"""

from __future__ import annotations


def longest_palindromic_subseq(s: str) -> int:
    """Length of the longest palindromic subsequence of ``s``."""
    n = len(s)
    if n == 0:
        return 0
    # prev[j] = answer for s[i+1..j]; curr[j] = answer for s[i..j].
    prev = [0] * n
    for i in range(n - 1, -1, -1):
        curr = [0] * n
        curr[i] = 1
        for j in range(i + 1, n):
            if s[i] == s[j]:
                curr[j] = prev[j - 1] + 2 if j - i > 1 else 2
            else:
                curr[j] = max(prev[j], curr[j - 1])
        prev = curr
    return prev[n - 1]


if __name__ == "__main__":
    assert longest_palindromic_subseq("bbbab") == 4
    assert longest_palindromic_subseq("cbbd") == 2
    assert longest_palindromic_subseq("abc") == 1
    assert longest_palindromic_subseq("racecar") == 7
    assert longest_palindromic_subseq("agbdba") == 5
    # Edge cases: empty string, single character, all same / no repeats
    assert longest_palindromic_subseq("") == 0
    assert longest_palindromic_subseq("a") == 1
    assert longest_palindromic_subseq("aa") == 2
    assert longest_palindromic_subseq("ab") == 1
    assert longest_palindromic_subseq("aaaa") == 4
    print("longest_palindromic_subsequence: OK")
