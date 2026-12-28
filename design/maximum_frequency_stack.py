"""
Problem: Maximum Frequency Stack
Design a stack-like data structure. push(val) pushes val onto the
stack. pop() removes and returns the most frequent element; if several
elements tie for the highest frequency, the one closest to the top of
the stack (most recently pushed among those at that frequency) is
removed and returned.

Example: push 5, 7, 5, 7, 4, 5
         pop() -> 5  (frequency 3)
         pop() -> 7  (5 and 7 both frequency 2; 7 was pushed later)
         pop() -> 5
         pop() -> 4  (all frequency 1; 4 is nearest the top)

Approach: Keep a frequency counter per value plus one stack per
frequency level: group[f] holds, in push order, every value whose
current frequency reached f when it was pushed. push increments the
value's frequency and appends it to that level's stack, tracking the
maximum frequency seen. pop takes the top of the highest non-empty
level — by construction that is the most recent value at the maximum
frequency — decrements its counter, and lowers the maximum when a
level empties. Every operation touches only the top of one list.

Time Complexity: O(1) per push/pop
Space Complexity: O(n) for n pushed elements
"""

from __future__ import annotations

from collections import defaultdict


class FreqStack:
    """Stack that pops the most frequent element, ties by recency."""

    def __init__(self) -> None:
        self._freq: dict[int, int] = defaultdict(int)
        self._group: dict[int, list[int]] = defaultdict(list)
        self._max_freq = 0

    def push(self, val: int) -> None:
        """Push val, recording it at its new frequency level."""
        self._freq[val] += 1
        level = self._freq[val]
        self._group[level].append(val)
        if level > self._max_freq:
            self._max_freq = level

    def pop(self) -> int:
        """Remove and return the most frequent, most recent element."""
        if self._max_freq == 0:
            raise IndexError("pop from empty FreqStack")
        val = self._group[self._max_freq].pop()
        self._freq[val] -= 1
        if not self._group[self._max_freq]:
            self._max_freq -= 1
        return val


if __name__ == "__main__":
    stack = FreqStack()
    for value in (5, 7, 5, 7, 4, 5):
        stack.push(value)
    assert [stack.pop() for _ in range(4)] == [5, 7, 5, 4]
    single = FreqStack()
    single.push(42)
    assert single.pop() == 42
    print("maximum_frequency_stack: OK")
