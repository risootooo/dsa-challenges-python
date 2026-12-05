"""
Problem: Remove Nth Node From End of List
Given the head of a linked list, remove the nth node from the end of
the list and return its head.
Example: 1 -> 2 -> 3 -> 4 -> 5, n = 2 -> 1 -> 2 -> 3 -> 5;
1, n = 1 -> (empty); 1 -> 2, n = 1 -> 1

Approach: One pass with a dummy head and two pointers kept n apart.
Advance the fast pointer n steps from the dummy, then move both until
fast reaches the last node; slow then sits just before the target, so
slow.next is unlinked. The dummy makes removing the head (n == length)
the same operation as any other removal. An out-of-range n raises
ValueError instead of silently corrupting the list.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ListNode:
    val: int
    next: ListNode | None = None


def remove_nth_from_end(head: ListNode | None, n: int) -> ListNode | None:
    """Remove the nth node from the end and return the new head."""
    if n < 1:
        raise ValueError("n must be >= 1")
    dummy = ListNode(0, head)
    fast: ListNode = dummy
    for _ in range(n):
        if fast.next is None:
            raise ValueError("n exceeds the length of the list")
        fast = fast.next
    slow: ListNode | None = dummy
    while fast is not None and fast.next is not None:
        fast = fast.next
        slow = slow.next  # type: ignore[union-attr]
    # slow is the node before the target (never None: it starts at dummy).
    assert slow is not None and slow.next is not None
    slow.next = slow.next.next
    return dummy.next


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
    assert list_to_array(remove_nth_from_end(build_list([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert list_to_array(remove_nth_from_end(build_list([1]), 1)) == []
    assert list_to_array(remove_nth_from_end(build_list([1, 2]), 1)) == [1]
    assert list_to_array(remove_nth_from_end(build_list([1, 2]), 2)) == [2]
    try:
        remove_nth_from_end(None, 1)
    except ValueError:
        pass
    else:  # pragma: no cover
        raise AssertionError("empty list with n=1 should raise ValueError")
    print("remove_nth_node_from_end: OK")
