"""
Problem: Snakes and Ladders
On an n x n board whose squares are numbered 1..n^2 in boustrophedon
order starting at the bottom-left, each square either is plain (-1)
or holds a snake/ladder to another square. A move rolls a die
(1-6 squares forward, never past n^2); landing on a snake/ladder
square immediately moves you to its destination. Return the minimum
number of moves to reach square n^2 from square 1, or -1 if it is
unreachable.

Example: the classic 6x6 board with ladders 2->15 and 14->35 and a
         snake 17->13 (see __main__) -> 4
         [[-1, -1], [-1, -1]] -> 1

Approach: Breadth-first search over squares 1..n^2, since every die
roll costs 1 and BFS therefore reaches the target in the fewest
moves. The only subtlety is translating a square number to board
coordinates: row-from-bottom = (square - 1) // n, the column runs
left-to-right on even rows-from-bottom and right-to-left on odd
ones, and the board list is stored top row first. A landing square
with a snake/ladder is replaced by its destination before the
visited check, so each square is enqueued at most once.

Time Complexity: O(n^2) squares, 6 rolls each
Space Complexity: O(n^2)
"""

from __future__ import annotations

from collections import deque


def snakes_and_ladders(board: list[list[int]]) -> int:
    """Return the minimum die rolls from square 1 to n^2, or -1."""
    n = len(board)
    if n == 0:
        return -1
    target = n * n
    if target == 1:
        return 0

    def destination(square: int) -> int:
        row_from_bottom, offset = divmod(square - 1, n)
        row = n - 1 - row_from_bottom
        col = offset if row_from_bottom % 2 == 0 else n - 1 - offset
        jump = board[row][col]
        return jump if jump != -1 else square

    visited = {1}
    queue: deque[tuple[int, int]] = deque([(1, 0)])
    while queue:
        square, moves = queue.popleft()
        for roll in range(1, 7):
            landing = square + roll
            if landing > target:
                break
            nxt = destination(landing)
            if nxt == target:
                return moves + 1
            if nxt not in visited:
                visited.add(nxt)
                queue.append((nxt, moves + 1))
    return -1


if __name__ == "__main__":
    classic = [
        [-1, -1, -1, -1, -1, -1],
        [-1, -1, -1, -1, -1, -1],
        [-1, -1, -1, -1, -1, -1],
        [-1, 35, -1, -1, 13, -1],
        [-1, -1, -1, -1, -1, -1],
        [-1, 15, -1, -1, -1, -1],
    ]
    assert snakes_and_ladders(classic) == 4
    assert snakes_and_ladders([[-1, -1], [-1, -1]]) == 1
    assert snakes_and_ladders([[-1]]) == 0
    assert snakes_and_ladders([]) == -1
    # Every reachable square snakes back to 1: target unreachable.
    assert snakes_and_ladders([[1, 1, 1], [1, 1, 1], [-1, 1, 1]]) == -1
    print("snakes_and_ladders: OK")
