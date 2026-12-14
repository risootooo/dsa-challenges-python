"""
Problem: Alien Dictionary
Given a list of words sorted lexicographically by the rules of an
unknown alien alphabet, derive the order of its letters. Return any
valid ordering of all letters that appear; return "" if no ordering
is consistent with the list.
Example: ["wrt", "wrf", "er", "ett", "rftt"] -> "wertf"
         ["z", "x", "z"] -> "" (the constraints form a cycle)

Approach: Only adjacent word pairs carry information, and only at
their first differing position: that pair of letters gives one
precedence edge (earlier word's letter before the later word's). If
one word is a prefix of the next, the shorter must come first — a
longer word before its own prefix is an immediate contradiction.
Collect every letter that appears as a node, add the precedence
edges, then topologically sort with Kahn's algorithm (repeatedly
emit a letter with in-degree zero). If fewer letters are emitted
than exist, the remaining ones sit on a cycle and the answer is "".
Letters with no constraints can appear anywhere, so ties are broken
by first appearance to keep the output deterministic.

Time Complexity: O(total characters) — one scan of adjacent pairs,
then each node and edge is processed once
Space Complexity: O(total characters) worst case for the graph,
O(alphabet) for the ordering itself
"""

from __future__ import annotations

from collections import deque


def alien_order(words: list[str]) -> str:
    """Return a letter ordering consistent with the sorted ``words``.

    Returns "" when the words are contradictory (a longer word before
    its own prefix, or cyclic precedence constraints). An empty list
    yields "" and a single word yields its distinct letters in order
    of first appearance.
    """
    # Nodes: every distinct letter, in first-appearance order.
    neighbours: dict[str, set[str]] = {}
    for word in words:
        for letter in word:
            neighbours.setdefault(letter, set())
    in_degree: dict[str, int] = {letter: 0 for letter in neighbours}

    for earlier, later in zip(words, words[1:]):
        for first, second in zip(earlier, later):
            if first != second:
                if second not in neighbours[first]:
                    neighbours[first].add(second)
                    in_degree[second] += 1
                break
        else:
            # No differing position: one word is a prefix of the other.
            if len(earlier) > len(later):
                return ""

    ready = deque(
        letter for letter in neighbours if in_degree[letter] == 0
    )
    order: list[str] = []
    while ready:
        letter = ready.popleft()
        order.append(letter)
        # First-appearance order keeps the result deterministic.
        for nxt in neighbours:
            if nxt in neighbours[letter]:
                in_degree[nxt] -= 1
                if in_degree[nxt] == 0:
                    ready.append(nxt)

    if len(order) != len(neighbours):
        return ""  # the un-emitted letters form a cycle
    return "".join(order)


if __name__ == "__main__":
    assert alien_order(["wrt", "wrf", "er", "ett", "rftt"]) == "wertf"
    assert alien_order(["z", "x"]) == "zx"
    assert alien_order(["z", "x", "z"]) == ""
    assert alien_order(["abc", "ab"]) == ""  # prefix contradiction
    assert alien_order(["ab", "abc"]) == "abc"
    assert alien_order(["a", "b", "c"]) == "abc"
    # Edge cases: empty list, single word, repeated letters, empty word
    assert alien_order([]) == ""
    assert alien_order(["abc"]) == "abc"
    assert alien_order(["aab"]) == "ab"
    assert alien_order(["", "a"]) == "a"
    assert alien_order(["a", ""]) == ""
    # Every letter that appears is present exactly once
    result = alien_order(["baa", "abcd", "abca", "cab", "cad"])
    assert sorted(result) == ["a", "b", "c", "d"]
    print("alien_order: OK")
