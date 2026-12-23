"""
Problem: Insert Delete GetRandom O(1)
Design a set supporting insert, remove, and get_random (uniform
over current elements), each in average O(1) time.

Example: insert(1) -> True, remove(2) -> False, insert(2) -> True,
get_random() -> 1 or 2, remove(1) -> True, insert(2) -> False,
get_random() -> 2

Approach: Keep elements in a list (uniform random index gives a
uniform element) plus a hash map from value to its list index.
Removal swaps the last element into the vacated slot and updates
its recorded index, so no shifting is ever needed and every
operation stays O(1) average.

Time Complexity: O(1) average for insert, remove, and get_random
Space Complexity: O(n)
"""

from __future__ import annotations

import random


class RandomizedSet:
    """Set with O(1) insert/remove and uniform random access."""

    def __init__(self, seed: int | None = None) -> None:
        self._values: list[int] = []
        self._index: dict[int, int] = {}
        self._rng = random.Random(seed)

    def insert(self, val: int) -> bool:
        """Add val; return False if it was already present."""
        if val in self._index:
            return False
        self._index[val] = len(self._values)
        self._values.append(val)
        return True

    def remove(self, val: int) -> bool:
        """Remove val; return False if it was absent."""
        if val not in self._index:
            return False
        slot = self._index.pop(val)
        last = self._values[-1]
        self._values[slot] = last
        self._index[last] = slot
        self._values.pop()
        if slot == len(self._values):
            # Removed element was itself the last one.
            self._index.pop(last, None)
        return True

    def get_random(self) -> int:
        """Return a uniformly random current element."""
        if not self._values:
            raise IndexError("get_random from an empty set")
        return self._values[self._rng.randrange(len(self._values))]

    def __len__(self) -> int:
        return len(self._values)

    def __contains__(self, val: int) -> bool:
        return val in self._index


if __name__ == "__main__":
    s = RandomizedSet(seed=42)
    assert s.insert(1) is True
    assert s.remove(2) is False
    assert s.insert(2) is True
    assert s.get_random() in (1, 2)
    assert s.remove(1) is True
    assert s.insert(2) is False
    assert s.get_random() == 2
    assert len(s) == 1 and 2 in s and 1 not in s
    print("insert_delete_getrandom: OK")
