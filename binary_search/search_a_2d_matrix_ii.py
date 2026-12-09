"""
Problem: Search a 2D Matrix II
Write an efficient algorithm that searches for a value target in an
m x n integer matrix. The matrix has the following properties: integers
in each row are sorted in ascending order from left to right, and
integers in each column are sorted in ascending order from top to
bottom. Return True if target exists in the matrix, else False.
Example: [[1,4,7,11,15],[2,5,8,12,19],[3,6,9,16,22],
          [10,13,14,17,24],[18,21,23,26,30]], target 5 -> True;
         same matrix, target 20 -> False

Approach: Staircase search from the top-right corner. That cell is the
largest in its row and the smallest in its column, so comparing it with
target eliminates a whole row (move down when it is too small) or a
whole column (move left when it is too large) at every step.

Time Complexity: O(m + n)
Space Complexity: O(1)
"""

from __future__ import annotations


def search_matrix_ii(matrix: list[list[int]], target: int) -> bool:
    """Return True if ``target`` occurs in the row/column-sorted matrix."""
    if not matrix or not matrix[0]:
        return False
    row, col = 0, len(matrix[0]) - 1
    while row < len(matrix) and col >= 0:
        value = matrix[row][col]
        if value == target:
            return True
        if value < target:
            row += 1
        else:
            col -= 1
    return False


if __name__ == "__main__":
    grid = [
        [1, 4, 7, 11, 15],
        [2, 5, 8, 12, 19],
        [3, 6, 9, 16, 22],
        [10, 13, 14, 17, 24],
        [18, 21, 23, 26, 30],
    ]
    assert search_matrix_ii(grid, 5) is True
    assert search_matrix_ii(grid, 20) is False
    assert search_matrix_ii(grid, 1) is True
    assert search_matrix_ii(grid, 30) is True
    assert search_matrix_ii(grid, 0) is False
    assert search_matrix_ii(grid, 31) is False
    # Edge cases: empty matrix, empty row, single cell, single row/column
    assert search_matrix_ii([], 1) is False
    assert search_matrix_ii([[]], 1) is False
    assert search_matrix_ii([[1]], 1) is True
    assert search_matrix_ii([[1]], 2) is False
    assert search_matrix_ii([[1, 3, 5]], 3) is True
    assert search_matrix_ii([[1], [3], [5]], 4) is False
    print("search_matrix_ii: OK")
