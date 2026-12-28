"""
Problem: Open the Lock
A lock has 4 circular wheels, each showing a digit 0-9, starting at
"0000". One move turns a single wheel one slot forward or backward
(9 wraps to 0 and vice versa). Given a list of deadend combinations
that must never be shown and a target combination, return the minimum
number of moves to reach the target, or -1 if it is unreachable.

Example: deadends = ["0201","0101","0102","1212","2002"],
         target = "0202" -> 6
         deadends = ["8888"], target = "0009" -> 1
         deadends = ["8887","8889","8878","8898","8788","8988",
                     "7888","9888"], target = "8888" -> -1

Approach: Breadth-first search over the 10^4 combinations. Each state
has 8 neighbours (4 wheels x 2 directions, digits taken mod 10), and
every move costs 1, so the first time BFS reaches the target the
distance is minimal. Deadends are seeded into the visited set so they
are never enqueued; if "0000" itself is a deadend the lock cannot
move at all and the answer is -1 unless the target is the start,
which is handled before the deadend check only when it is reachable
without moving — a deadend start still blocks it, matching the
standard statement.

Time Complexity: O(10^4) states, 8 neighbours each
Space Complexity: O(10^4)
"""

from __future__ import annotations

from collections import deque


def open_lock(deadends: list[str], target: str) -> int:
    """Return the minimum wheel moves from "0000" to target, or -1."""
    blocked = set(deadends)
    if "0000" in blocked:
        return -1
    if target == "0000":
        return 0
    visited = blocked | {"0000"}
    queue: deque[tuple[str, int]] = deque([("0000", 0)])
    while queue:
        state, moves = queue.popleft()
        for i in range(4):
            digit = int(state[i])
            for step in (1, -1):
                neighbour = (state[:i] + str((digit + step) % 10)
                             + state[i + 1:])
                if neighbour == target:
                    return moves + 1
                if neighbour not in visited:
                    visited.add(neighbour)
                    queue.append((neighbour, moves + 1))
    return -1


if __name__ == "__main__":
    assert open_lock(
        ["0201", "0101", "0102", "1212", "2002"], "0202") == 6
    assert open_lock(["8888"], "0009") == 1
    assert open_lock(
        ["8887", "8889", "8878", "8898", "8788", "8988", "7888",
         "9888"], "8888") == -1
    assert open_lock([], "0000") == 0
    assert open_lock(["0000"], "0000") == -1
    print("open_the_lock: OK")
