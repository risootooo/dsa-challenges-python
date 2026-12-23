"""
Problem: Minimum Number of Arrows to Burst Balloons
Balloons span horizontal intervals [x_start, x_end]. An arrow shot
at position x bursts every balloon whose interval contains x.
Return the minimum number of arrows needed to burst all balloons.

Example: points=[[10,16],[2,8],[1,6],[7,12]] -> 2

Approach: Greedy by earliest end, the classic interval-scheduling
argument. Sort by end coordinate and shoot at the earliest ending
balloon's end: that arrow bursts everything overlapping that point,
and no solution can burst that balloon with an arrow further right
without losing coverage. Skip all balloons the arrow bursts and
repeat.

Time Complexity: O(n log n)
Space Complexity: O(n) for the sorted copy
"""

from __future__ import annotations


def find_min_arrow_shots(points: list[list[int]]) -> int:
    """Minimum arrows to burst every balloon interval."""
    for start, end in points:
        if start > end:
            raise ValueError("interval start must not exceed end")
    if not points:
        return 0
    ordered = sorted(points, key=lambda p: p[1])
    arrows = 1
    arrow_at = ordered[0][1]
    for start, end in ordered[1:]:
        if start > arrow_at:
            arrows += 1
            arrow_at = end
    return arrows


if __name__ == "__main__":
    assert find_min_arrow_shots([[10, 16], [2, 8], [1, 6], [7, 12]]) == 2
    assert find_min_arrow_shots([[1, 2], [3, 4], [5, 6], [7, 8]]) == 4
    assert find_min_arrow_shots([[1, 2], [2, 3], [3, 4], [4, 5]]) == 2
    assert find_min_arrow_shots([]) == 0
    assert find_min_arrow_shots([[5, 5]]) == 1
    print("minimum_number_of_arrows_to_burst_balloons: OK")
