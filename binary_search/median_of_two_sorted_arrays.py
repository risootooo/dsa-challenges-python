"""
Problem: Median of Two Sorted Arrays
Given two sorted arrays nums1 and nums2 of sizes m and n, return the
median of the two sorted arrays, in O(log(min(m, n))) time.
Example: nums1=[1,3], nums2=[2] -> 2.0; nums1=[1,2], nums2=[3,4] ->
2.5; nums1=[], nums2=[1] -> 1.0

Approach: Binary search for the correct partition of the shorter
array. Choose a cut i in nums1 and the complementary cut
j = (m + n + 1) // 2 - i in nums2, so the left halves together hold
exactly half of all elements (rounded up). The partition is correct
when every left element is at most every right element, i.e.
nums1[i-1] <= nums2[j] and nums2[j-1] <= nums1[i]; boundary cuts use
-infinity / +infinity sentinels. If nums1's left max is too large the
cut moves left, and vice versa. With the correct partition, an odd
total gives max(left) as the median and an even total averages
max(left) with min(right). Neither input is mutated. When both arrays
are empty the median is undefined and ValueError is raised.

Time Complexity: O(log(min(m, n))) — binary search over the shorter array
Space Complexity: O(1)
"""

from __future__ import annotations


def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    """Return the median of the merged order of two sorted arrays.

    Raises ValueError when both arrays are empty.
    """
    if not nums1 and not nums2:
        raise ValueError("median of two empty arrays is undefined")
    # Binary search over the shorter array keeps the cut in range.
    if len(nums1) > len(nums2):
        nums1, nums2 = nums2, nums1
    m, n = len(nums1), len(nums2)
    total_left = (m + n + 1) // 2
    lo, hi = 0, m
    neg_inf = float("-inf")
    pos_inf = float("inf")
    while lo <= hi:
        i = (lo + hi) // 2  # elements taken from nums1
        j = total_left - i  # elements taken from nums2
        left1 = nums1[i - 1] if i > 0 else neg_inf
        right1 = nums1[i] if i < m else pos_inf
        left2 = nums2[j - 1] if j > 0 else neg_inf
        right2 = nums2[j] if j < n else pos_inf
        if left1 <= right2 and left2 <= right1:
            if (m + n) % 2 == 1:
                return float(max(left1, left2))
            return (max(left1, left2) + min(right1, right2)) / 2.0
        if left1 > right2:
            hi = i - 1  # took too many from nums1
        else:
            lo = i + 1  # took too few from nums1
    raise AssertionError("unreachable: a valid partition always exists")


if __name__ == "__main__":
    assert find_median_sorted_arrays([1, 3], [2]) == 2.0
    assert find_median_sorted_arrays([1, 2], [3, 4]) == 2.5
    assert find_median_sorted_arrays([], [1]) == 1.0
    assert find_median_sorted_arrays([2], []) == 2.0
    assert find_median_sorted_arrays([1, 2, 3, 4, 5], [6, 7, 8, 9, 10]) == 5.5
    assert find_median_sorted_arrays([1, 3, 5], [2, 4, 6]) == 3.5
    assert find_median_sorted_arrays([-5, -1], [0, 10]) == -0.5
    assert find_median_sorted_arrays([1, 1, 1], [1, 1]) == 1.0
    # Edge cases: single elements, one empty side, no-solution (both empty)
    assert find_median_sorted_arrays([7], [7]) == 7.0
    assert find_median_sorted_arrays([], [2, 3]) == 2.5
    try:
        find_median_sorted_arrays([], [])
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for two empty arrays")
    # Inputs must not be mutated
    a, b = [1, 4], [2, 3]
    assert find_median_sorted_arrays(a, b) == 2.5
    assert a == [1, 4] and b == [2, 3]
    print("median_of_two_sorted_arrays: OK")
