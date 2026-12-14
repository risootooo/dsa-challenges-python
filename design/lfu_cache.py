"""
Problem: LFU Cache
Design a cache with a fixed capacity that evicts the least
frequently used key when full; ties are broken by evicting the
least recently used key among those with the smallest frequency.
``get`` returns the value or -1 when absent, ``put`` inserts or
updates. Both operations count as a use of the key.
Example: capacity 2 — put(1, 1), put(2, 2), get(1) -> 1,
         put(3, 3) evicts 2 (used once, vs 1 used twice),
         get(2) -> -1, get(3) -> 3, put(4, 4) evicts 1
         (1 and 3 both used twice; 1 is less recent), get(1) -> -1

Approach: Group keys into frequency buckets, each an OrderedDict
kept in least-to-most-recent order, and track ``min_freq`` — the
smallest frequency currently present. A use moves the key from
bucket f to the end of bucket f+1; if that empties bucket f and f
was ``min_freq``, ``min_freq`` rises by one (the moved key itself
sits at f+1, so no smaller non-empty bucket can exist). Eviction
pops the front item of the ``min_freq`` bucket, which is exactly
the least-frequently-then-least-recently used key. A freshly
inserted key starts at frequency 1, resetting ``min_freq`` to 1.
Every step is a constant number of dict operations.

Time Complexity: O(1) for both get and put
Space Complexity: O(capacity)
"""

from __future__ import annotations

from collections import OrderedDict


class LFUCache:
    """Least-frequently-used cache with LRU tie-breaking, O(1) ops."""

    def __init__(self, capacity: int) -> None:
        if capacity < 0:
            raise ValueError(f"capacity must be >= 0, got {capacity}")
        self.capacity = capacity
        self._values: dict[int, int] = {}
        self._freq: dict[int, int] = {}
        # frequency -> keys at that frequency, least recent first
        self._buckets: dict[int, OrderedDict[int, None]] = {}
        self._min_freq = 0

    def _touch(self, key: int) -> None:
        """Record one use of ``key``, moving it up a frequency bucket."""
        freq = self._freq[key]
        bucket = self._buckets[freq]
        del bucket[key]
        if not bucket:
            del self._buckets[freq]
            if self._min_freq == freq:
                self._min_freq = freq + 1
        self._freq[key] = freq + 1
        self._buckets.setdefault(freq + 1, OrderedDict())[key] = None

    def get(self, key: int) -> int:
        """Return the value for ``key`` (counting as a use), else -1."""
        if key not in self._values:
            return -1
        self._touch(key)
        return self._values[key]

    def put(self, key: int, value: int) -> None:
        """Insert or update ``key``, evicting the LFU key if full."""
        if self.capacity == 0:
            return
        if key in self._values:
            self._values[key] = value
            self._touch(key)
            return
        if len(self._values) >= self.capacity:
            bucket = self._buckets[self._min_freq]
            evicted, _ = bucket.popitem(last=False)
            if not bucket:
                del self._buckets[self._min_freq]
            del self._values[evicted]
            del self._freq[evicted]
        self._values[key] = value
        self._freq[key] = 1
        self._buckets.setdefault(1, OrderedDict())[key] = None
        self._min_freq = 1


if __name__ == "__main__":
    cache = LFUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)  # evicts 2 (least frequently used)
    assert cache.get(2) == -1
    assert cache.get(3) == 3
    cache.put(4, 4)  # evicts 1 (tied frequency, least recent)
    assert cache.get(1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4
    # Edge cases: zero capacity stores nothing; capacity one
    empty = LFUCache(0)
    empty.put(1, 1)
    assert empty.get(1) == -1
    single = LFUCache(1)
    single.put(1, 10)
    single.put(1, 20)  # update in place, no eviction
    assert single.get(1) == 20
    single.put(2, 30)  # evicts 1
    assert single.get(1) == -1
    assert single.get(2) == 30
    # No-solution input: negative capacity
    try:
        LFUCache(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for capacity -1")
    print("LFUCache: OK")
