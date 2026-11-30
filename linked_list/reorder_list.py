"""
Problem: Reorder List
Given the head of a singly linked list L0 -> L1 -> ... -> Ln-1 -> Ln,
reorder it in place to L0 -> Ln -> L1 -> Ln-1 -> L2 -> Ln-2 -> ...
without changing the node values.
Example: 1 -> 2 -> 3 -> 4  becomes  1 -> 4 -> 2 -> 3;
         1 -> 2 -> 3 -> 4 -> 5  becomes  1 -> 5 -> 2 -> 4 -> 3

Approach: Three classic passes, all in place. (1) Find the middle
with slow/fast pointers, so the first half has at least as many
nodes as the second. (2) Reverse the second half. (3) Interleave:
splice one node from the reversed second half after each node of
the first half. Because the first half is never shorter, the merge
ends exactly when the second half runs out.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ListNode:
    val: int
    next: ListNode | None = None


def reorder_list(head: ListNode | None) -> ListNode | None:
    """Reorder the list in place as L0 -> Ln -> L1 -> Ln-1 -> ...

    Returns the (unchanged) head for convenience; the reordering
    itself is done by rewiring the existing nodes.
    """
    if head is None or head.next is None:
        return head

    # (1) Middle: slow stops at the last node of the first half.
    slow = head
    fast = head
    while fast.next is not None and fast.next.next is not None:
        slow = slow.next  # type: ignore[union-attr]
        fast = fast.next.next
    second = slow.next
    slow.next = None

    # (2) Reverse the second half.
    prev: ListNode | None = None
    current = second
    while current is not None:
        nxt = current.next
        current.next = prev
        prev = current
        current = nxt
    second = prev

    # (3) Interleave the two halves.
    first = head
    while second is not None:
        next_first = first.next
        next_second = second.next
        first.next = second
        second.next = next_first
        first = next_first  # type: ignore[assignment]
        second = next_second
    return head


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
    assert list_to_array(reorder_list(build_list([1, 2, 3, 4]))) == [1, 4, 2, 3]
    assert list_to_array(reorder_list(build_list([1, 2, 3, 4, 5]))) == [1, 5, 2, 4, 3]
    assert list_to_array(reorder_list(build_list([1, 2, 3]))) == [1, 3, 2]
    # Edge cases: empty list, single node, two nodes
    assert reorder_list(None) is None
    assert list_to_array(reorder_list(build_list([1]))) == [1]
    assert list_to_array(reorder_list(build_list([1, 2]))) == [1, 2]
    print("reorder_list: OK")
