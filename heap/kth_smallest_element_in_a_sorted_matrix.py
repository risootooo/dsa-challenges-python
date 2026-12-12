"""
Problem: Kth Smallest Element in a Sorted Matrix
Given an n x n matrix where each row and each column is sorted in
ascending order, return the kth smallest element (1-indexed, counting
duplicates with multiplicity).
Example: [[1,5,9],[10,11,13],[12,13,15]], k=8 -> 13;
[[-5]], k=1 -> -5

Approach: Treat the rows as sorted streams and merge them with a
min-heap, the same pattern as merging k sorted lists. Seed the heap
with the first element of every row; repeatedly pop the smallest
value and push the next element from that same row. The kth pop is
the answer, and the search stops there instead of sorting all n^2
values. Only the row ordering is needed for correctness; the column
ordering is what bounds the heap to one entry per row in practice.
The matrix is never mutated. An empty matrix, an empty row, or a k
outside 1..(number of elements) raises ValueError.

Time Complexity: O((n + k) log n) — n seeds, then k pops/pushes
Space Complexity: O(n) for the heap (one entry per row)
"""

from __future__ import annotations

import heapq


def kth_smallest(matrix: list[list[int]], k: int) -> int:
    """Return the kth smallest element of a row/column-sorted matrix.

    Raises ValueError for an empty matrix or an out-of-range ``k``.
    """
    if not matrix or any(len(row) == 0 for row in matrix):
        raise ValueError("matrix must be non-empty with non-empty rows")
    total = sum(len(row) for row in matrix)
    if not 1 <= k <= total:
        raise ValueError(f"k={k} outside 1..{total}")

    # Heap entries: (value, row, column) — value decides the order.
    heap: list[tuple[int, int, int]] = [
        (row[0], r, 0) for r, row in enumerate(matrix)
    ]
    heapq.heapify(heap)
    answer = heap[0][0]
    for _ in range(k):
        answer, r, c = heapq.heappop(heap)
        if c + 1 < len(matrix[r]):
            heapq.heappush(heap, (matrix[r][c + 1], r, c + 1))
    return answer


if __name__ == "__main__":
    matrix = [[1, 5, 9], [10, 11, 13], [12, 13, 15]]
    assert kth_smallest(matrix, 8) == 13
    assert kth_smallest(matrix, 1) == 1
    assert kth_smallest(matrix, 9) == 15
    assert kth_smallest([[-5]], 1) == -5
    # Duplicates count with multiplicity
    assert kth_smallest([[1, 2], [1, 3]], 2) == 1
    assert kth_smallest([[1, 2], [1, 3]], 3) == 2
    # Negatives and a single row / single column
    assert kth_smallest([[-10, -3, 0], [-5, 2, 4], [-1, 3, 9]], 5) == 0
    assert kth_smallest([[2, 4, 6, 8]], 3) == 6
    assert kth_smallest([[2], [4], [6]], 2) == 4
    # Edge cases: empty matrix, empty row, k out of range (no-solution)
    for bad_matrix, bad_k in [([], 1), ([[]], 1), (matrix, 0), (matrix, 10)]:
        try:
            kth_smallest(bad_matrix, bad_k)
        except ValueError:
            pass
        else:
            raise AssertionError(
                f"expected ValueError for {bad_matrix}, k={bad_k}"
            )
    # Input must not be mutated, and every k matches the sorted order
    flat = sorted(value for row in matrix for value in row)
    for rank, expected in enumerate(flat, start=1):
        assert kth_smallest(matrix, rank) == expected
    assert matrix == [[1, 5, 9], [10, 11, 13], [12, 13, 15]]
    print("kth_smallest_element_in_a_sorted_matrix: OK")
