"""
Problem: Maximal Square
Given a binary matrix of "0"/"1" strings, return the area of the
largest square consisting only of "1"s.
Example: [["1","0","1","0","0"],["1","0","1","1","1"],
["1","1","1","1","1"],["1","0","0","1","0"]] -> 4

Approach: DP where dp[c] is the side length of the largest all-ones
square whose bottom-right corner is the current cell. A "1" extends
the square only as far as its top, left and top-left neighbours all
allow: side = 1 + min(top, left, top-left). One rolling row plus the
saved top-left value keeps space O(cols).

Time Complexity: O(rows * cols)
Space Complexity: O(cols)
"""

from __future__ import annotations


def maximal_square(matrix: list[list[str]]) -> int:
    """Area of the largest all-"1" square in a binary matrix."""
    if not matrix or not matrix[0]:
        return 0
    cols = len(matrix[0])
    dp = [0] * (cols + 1)
    best = 0
    for row in matrix:
        prev = 0  # top-left value from the previous row
        for c, cell in enumerate(row, start=1):
            top = dp[c]
            if cell == "1":
                dp[c] = 1 + min(top, dp[c - 1], prev)
                best = max(best, dp[c])
            else:
                dp[c] = 0
            prev = top
    return best * best


if __name__ == "__main__":
    assert maximal_square(
        [
            ["1", "0", "1", "0", "0"],
            ["1", "0", "1", "1", "1"],
            ["1", "1", "1", "1", "1"],
            ["1", "0", "0", "1", "0"],
        ]
    ) == 4
    assert maximal_square([["0", "1"], ["1", "0"]]) == 1
    assert maximal_square([["0"]]) == 0
    assert maximal_square([["1"]]) == 1
    assert maximal_square([]) == 0
    assert maximal_square([["1", "1"], ["1", "1"]]) == 4
    print("maximal_square: OK")
