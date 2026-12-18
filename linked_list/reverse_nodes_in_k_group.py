"""
Problem: Reverse Nodes in k-Group
Given the head of a linked list, reverse the nodes k at a time and
return the modified list. Nodes in a final group shorter than k keep
their original order; node values must not be changed.
Example: 1 -> 2 -> 3 -> 4 -> 5, k = 2  becomes  2 -> 1 -> 4 -> 3 -> 5
         1 -> 2 -> 3 -> 4 -> 5, k = 3  becomes  3 -> 2 -> 1 -> 4 -> 5

Approach: Use a dummy head and repeatedly (1) probe k nodes ahead to
confirm a full group exists, (2) reverse that group in place by
rewiring next pointers, and (3) splice it back between the previous
group's tail and the remainder. The probe is what leaves a short
final group untouched.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ListNode:
    val: int
    next: ListNode | None = None


def reverse_k_group(head: ListNode | None, k: int) -> ListNode | None:
    """Reverse every full block of k nodes in place; return new head."""
    if k <= 1 or head is None:
        return head
    dummy = ListNode(0, head)
    group_prev = dummy
    while True:
        # Probe: is there a full group of k after group_prev?
        kth = group_prev
        for _ in range(k):
            kth = kth.next  # type: ignore[assignment]
            if kth is None:
                return dummy.next
        group_next = kth.next
        # Reverse [group_prev.next, kth] in place.
        prev: ListNode | None = group_next
        current = group_prev.next
        while current is not group_next:
            nxt = current.next  # type: ignore[union-attr]
            current.next = prev  # type: ignore[union-attr]
            prev = current
            current = nxt
        tail = group_prev.next
        group_prev.next = kth
        group_prev = tail  # type: ignore[assignment]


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
    assert list_to_array(reverse_k_group(build_list([1, 2, 3, 4, 5]), 2)) == [2, 1, 4, 3, 5]
    assert list_to_array(reverse_k_group(build_list([1, 2, 3, 4, 5]), 3)) == [3, 2, 1, 4, 5]
    assert list_to_array(reverse_k_group(build_list([1, 2, 3, 4]), 4)) == [4, 3, 2, 1]
    assert reverse_k_group(None, 2) is None
    assert list_to_array(reverse_k_group(build_list([1]), 5)) == [1]
    print("reverse_nodes_in_k_group: OK")
