"""
Problem: Regular Expression Matching
Given a string s and a pattern p, implement matching where '.' matches
any single character and '*' matches zero or more of the preceding
element. The match must cover the entire string, not a substring.

Example: s = "aa", p = "a"   -> False  (pattern too short)
         s = "aa", p = "a*"  -> True   ('*' repeats 'a' twice)
         s = "ab", p = ".*"  -> True   ('.*' matches anything)
         s = "aab", p = "c*a*b" -> True ('c*' matches zero c's)

Approach: DP over prefixes. dp[i][j] is True when s[:i] matches p[:j].
For a plain character or '.', dp[i][j] = dp[i-1][j-1] and the last
characters match. For '*', the element before it (p[j-2]) may be used
zero times — dp[i][j] = dp[i][j-2] — or, if it matches s[i-1], one
more time on top of a shorter string — dp[i-1][j]. That second branch
is what lets '*' consume arbitrarily many characters one at a time.
A '*' is never valid at the start of a pattern or after another '*'.

Time Complexity: O(|s| * |p|)
Space Complexity: O(|s| * |p|)
"""

from __future__ import annotations


def is_match(s: str, p: str) -> bool:
    """Return True iff pattern p (with '.' and '*') matches all of s."""
    m, n = len(s), len(p)
    dp = [[False] * (n + 1) for _ in range(m + 1)]
    dp[0][0] = True
    # Empty string can only match patterns like a*b*c* (all starred).
    for j in range(2, n + 1):
        if p[j - 1] == "*":
            dp[0][j] = dp[0][j - 2]
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if p[j - 1] == "*":
                # Zero uses of the starred element...
                dp[i][j] = dp[i][j - 2]
                # ...or one more use, if it matches s[i - 1].
                if p[j - 2] == "." or p[j - 2] == s[i - 1]:
                    dp[i][j] = dp[i][j] or dp[i - 1][j]
            elif p[j - 1] == "." or p[j - 1] == s[i - 1]:
                dp[i][j] = dp[i - 1][j - 1]
    return dp[m][n]


if __name__ == "__main__":
    assert is_match("aa", "a") is False
    assert is_match("aa", "a*") is True
    assert is_match("ab", ".*") is True
    assert is_match("aab", "c*a*b") is True
    assert is_match("mississippi", "mis*is*p*.") is False
    # Edge cases: empty string/pattern, dot needs a character
    assert is_match("", "") is True
    assert is_match("", "a*") is True
    assert is_match("", ".") is False
    assert is_match("a", "") is False
    assert is_match("a", ".") is True
    # Star must not let a wrong character through
    assert is_match("ab", "a*b") is True
    assert is_match("ba", "a*b") is False
    print("regular_expression_matching: OK")
