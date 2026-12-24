"""
Problem: Rotate List
Given the head of a singly linked list, rotate the list to the
right by k places (the last k nodes move to the front, order
preserved).

Example: 1 -> 2 -> 3 -> 4 -> 5, k = 2  gives  4 -> 5 -> 1 -> 2 -> 3

Approach: Measure the length and keep a handle on the tail.
Reduce k modulo the length so oversized rotations are free, then
close the list into a ring (tail.next = head) and walk to the node
just before the new head — length - k - 1 steps from the old head —
break the ring there, and return the following node as the head.
No nodes are created; only two pointers change.

Time Complexity: O(n)
Space Complexity: O(1) extra
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ListNode:
    val: int
    next: ListNode | None = None


def rotate_right(head: ListNode | None, k: int) -> ListNode | None:
    """Rotate a linked list right by k places, in place."""
    if head is None or head.next is None or k == 0:
        return head
    length = 1
    tail = head
    while tail.next is not None:
        tail = tail.next
        length += 1
    k %= length
    if k == 0:
        return head
    tail.next = head  # close into a ring
    new_tail = head
    for _ in range(length - k - 1):
        assert new_tail.next is not None
        new_tail = new_tail.next
    new_head = new_tail.next
    new_tail.next = None  # break the ring
    return new_head


def build_list(values: list[int]) -> ListNode | None:
    """Helper: build a linked list from Python values (for tests/demos)."""
    dummy = ListNode(0)
    tail = dummy
    for value in values:
        tail.next = ListNode(value)
        tail = tail.next
    return dummy.next


def list_to_array(head: ListNode | None) -> list[int]:
    """Helper: flatten a linked list into a Python list."""
    out: list[int] = []
    while head is not None:
        out.append(head.val)
        head = head.next
    return out


if __name__ == "__main__":
    assert list_to_array(rotate_right(build_list([1, 2, 3, 4, 5]), 2)) == [4, 5, 1, 2, 3]
    assert list_to_array(rotate_right(build_list([0, 1, 2]), 4)) == [2, 0, 1]
    assert list_to_array(rotate_right(build_list([1, 2]), 0)) == [1, 2]
    assert list_to_array(rotate_right(build_list([1]), 99)) == [1]
    assert rotate_right(None, 3) is None
    print("rotate_list: OK")
