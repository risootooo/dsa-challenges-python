"""
Problem: Longest Valid Parentheses
Given a string containing only '(' and ')', return the length of
the longest well-formed (valid) parentheses substring.

Example: "(()" -> 2; ")()())" -> 4; "" -> 0

Approach: Stack of indices, seeded with a sentinel base index -1
marking the position just before the current valid run. Push the
index of every '('; on ')', pop one opener — if the stack is then
empty, this ')' can never be matched, so it becomes the new base;
otherwise the valid run ending here spans from the new stack top
(the last unmatched position) to here, giving its length.

Time Complexity: O(n)
Space Complexity: O(n) worst case for the index stack
"""

from __future__ import annotations


def longest_valid_parentheses(s: str) -> int:
    """Length of the longest well-formed parentheses substring."""
    stack: list[int] = [-1]
    best = 0
    for i, char in enumerate(s):
        if char == "(":
            stack.append(i)
        elif char == ")":
            stack.pop()
            if not stack:
                stack.append(i)  # unmatched ')': new base
            else:
                best = max(best, i - stack[-1])
        else:
            raise ValueError("only '(' and ')' are allowed")
    return best


if __name__ == "__main__":
    assert longest_valid_parentheses("(()") == 2
    assert longest_valid_parentheses(")()())") == 4
    assert longest_valid_parentheses("") == 0
    assert longest_valid_parentheses("()(()") == 2
    assert longest_valid_parentheses("()(())") == 6
    assert longest_valid_parentheses(")))(((") == 0
    print("longest_valid_parentheses: OK")
