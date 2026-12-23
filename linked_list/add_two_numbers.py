"""
Problem: Add Two Numbers
Two non-negative integers are stored as linked lists with digits in
reverse order (least significant first), one digit per node. Add
them and return the sum as a linked list in the same format.

Example: 2 -> 4 -> 3 plus 5 -> 6 -> 4  gives  7 -> 0 -> 8
         (342 + 465 = 807)

Approach: Walk both lists together carrying the tens digit, exactly
like grade-school addition — reverse order means the lists are
already aligned from the least significant digit. A dummy head
avoids special-casing the first result node; the loop runs while
either list or the carry remains, so unequal lengths and a final
carry need no separate handling.

Time Complexity: O(max(m, n))
Space Complexity: O(max(m, n)) for the result list
"""

from __future__ import annotations

from dataclasses import dataclass


@dataclass
class ListNode:
    val: int
    next: ListNode | None = None


def add_two_numbers(
    l1: ListNode | None, l2: ListNode | None
) -> ListNode | None:
    """Sum of two reverse-order digit lists."""
    dummy = ListNode(0)
    tail = dummy
    carry = 0
    while l1 is not None or l2 is not None or carry:
        total = carry
        if l1 is not None:
            total += l1.val
            l1 = l1.next
        if l2 is not None:
            total += l2.val
            l2 = l2.next
        carry, digit = divmod(total, 10)
        tail.next = ListNode(digit)
        tail = tail.next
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
    assert list_to_array(add_two_numbers(
        build_list([2, 4, 3]), build_list([5, 6, 4]))) == [7, 0, 8]
    assert list_to_array(add_two_numbers(
        build_list([0]), build_list([0]))) == [0]
    assert list_to_array(add_two_numbers(
        build_list([9, 9, 9, 9, 9, 9, 9]),
        build_list([9, 9, 9, 9]))) == [8, 9, 9, 9, 0, 0, 0, 1]
    assert list_to_array(add_two_numbers(build_list([5]), None)) == [5]
    assert add_two_numbers(None, None) is None
    print("add_two_numbers: OK")
