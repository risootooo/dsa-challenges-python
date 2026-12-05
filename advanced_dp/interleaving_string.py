"""
Problem: Interleaving String
Given strings s1, s2 and s3, return True if s3 is formed by an
interleaving of s1 and s2: s3 is a merge that preserves the internal
order of each source string.
Example: s1="aabcc", s2="dbbca", s3="aadbbcbcac" -> True;
s1="aabcc", s2="dbbca", s3="aadbbbaccc" -> False; s1=s2="", s3="" -> True

Approach: dp[i][j] is True iff s3[:i+j] interleaves s1[:i] and s2[:j].
A state is reachable when the previous state is reachable and the next
character of s3 matches the next unused character of the source it is
taken from. Lengths must add up first, which rejects most mismatches
immediately. The table is kept as one rolling row: dp[j] before the
update is the state above, dp[j-1] after it is the state to the left.

Time Complexity: O(len(s1) * len(s2))
Space Complexity: O(len(s2))
"""

from __future__ import annotations


def is_interleave(s1: str, s2: str, s3: str) -> bool:
    """Return True iff s3 interleaves s1 and s2 preserving each order."""
    if len(s1) + len(s2) != len(s3):
        return False
    # Roll over the shorter string to keep the row small.
    if len(s2) > len(s1):
        s1, s2 = s2, s1
    dp = [False] * (len(s2) + 1)
    dp[0] = True
    for j in range(1, len(s2) + 1):
        dp[j] = dp[j - 1] and s2[j - 1] == s3[j - 1]
    for i in range(1, len(s1) + 1):
        dp[0] = dp[0] and s1[i - 1] == s3[i - 1]
        for j in range(1, len(s2) + 1):
            k = i + j - 1
            dp[j] = (dp[j] and s1[i - 1] == s3[k]) or (dp[j - 1] and s2[j - 1] == s3[k])
    return dp[len(s2)]


if __name__ == "__main__":
    assert is_interleave("aabcc", "dbbca", "aadbbcbcac") is True
    assert is_interleave("aabcc", "dbbca", "aadbbbaccc") is False
    assert is_interleave("", "", "") is True
    assert is_interleave("", "b", "b") is True
    assert is_interleave("a", "", "a") is True
    assert is_interleave("a", "", "b") is False
    print("interleaving_string: OK")
