"""
Problem: Copy List with Random Pointer
A linked list where each node has a `next` pointer and an extra
`random` pointer that may point to any node in the list or to
None. Return a deep copy of the list: every node in the copy is a
new node, and the copy's next/random wiring mirrors the original.
Example: (val, random index) [(7, None), (13, 0), (11, 4),
(10, 2), (1, 0)] -> a copy with the same values and random wiring,
sharing no node objects with the original.

Approach: Two passes with a hash map from original node to its
copy. Pass one creates a fresh node for every original, keyed by
the original node itself. Pass two wires each copy: its next is
the copy of the original's next, and its random is the copy of
the original's random — both are plain map lookups, with None
mapping to None. This avoids the interleaving trick's mutation
of the original list, at the cost of O(n) extra space.

Time Complexity: O(n)
Space Complexity: O(n)
"""

from __future__ import annotations

from dataclasses import dataclass, field


@dataclass(eq=False)
class Node:
    val: int
    next: Node | None = None
    random: Node | None = field(default=None, repr=False)


def copy_random_list(head: Node | None) -> Node | None:
    """Return a deep copy of the list headed by ``head``.

    The copy shares no node objects with the original, and the
    original list is left completely unchanged.
    """
    if head is None:
        return None

    copies: dict[Node, Node] = {}
    current = head
    while current is not None:
        copies[current] = Node(current.val)
        current = current.next

    current = head
    while current is not None:
        clone = copies[current]
        clone.next = copies.get(current.next) if current.next is not None else None
        clone.random = (
            copies.get(current.random) if current.random is not None else None
        )
        current = current.next
    return copies[head]


def build_list(pairs: list[tuple[int, int | None]]) -> Node | None:
    """Helper: build a list from (value, random index) pairs."""
    nodes = [Node(value) for value, _ in pairs]
    for i, node in enumerate(nodes):
        node.next = nodes[i + 1] if i + 1 < len(nodes) else None
        random_index = pairs[i][1]
        node.random = nodes[random_index] if random_index is not None else None
    return nodes[0] if nodes else None


def list_to_pairs(head: Node | None) -> list[tuple[int, int | None]]:
    """Helper: flatten a list into (value, random index) pairs."""
    index: dict[Node, int] = {}
    current = head
    position = 0
    while current is not None:
        index[current] = position
        position += 1
        current = current.next
    pairs: list[tuple[int, int | None]] = []
    current = head
    while current is not None:
        pairs.append(
            (current.val, index[current.random] if current.random is not None else None)
        )
        current = current.next
    return pairs


def collect_nodes(head: Node | None) -> list[Node]:
    """Helper: the node objects of a list, in order."""
    nodes: list[Node] = []
    while head is not None:
        nodes.append(head)
        head = head.next
    return nodes


if __name__ == "__main__":
    spec = [(7, None), (13, 0), (11, 4), (10, 2), (1, 0)]
    original = build_list(spec)
    copied = copy_random_list(original)
    assert list_to_pairs(copied) == spec
    # A deep copy shares no node objects with the original
    original_nodes = collect_nodes(original)
    copied_nodes = collect_nodes(copied)
    assert len(copied_nodes) == len(original_nodes)
    assert all(c is not o for c, o in zip(copied_nodes, original_nodes))
    # Mutating the copy leaves the original untouched
    assert copied is not None
    copied.val = 99
    assert list_to_pairs(original) == spec
    # Self-random and backward-random wiring
    assert list_to_pairs(copy_random_list(build_list([(1, 0)]))) == [(1, 0)]
    assert list_to_pairs(copy_random_list(build_list([(1, 1), (2, 0)]))) == [
        (1, 1),
        (2, 0),
    ]
    # Edge cases: empty list, single node with no random pointer
    assert copy_random_list(None) is None
    assert list_to_pairs(copy_random_list(build_list([(5, None)]))) == [(5, None)]
    print("copy_list_with_random_pointer: OK")
