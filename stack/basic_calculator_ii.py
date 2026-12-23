"""
Problem: Basic Calculator II
Evaluate an arithmetic expression containing non-negative integers
and the operators + - * / (no parentheses). Division truncates
toward zero. Spaces may appear anywhere.

Example: "3+2*2" -> 7; " 3/2 " -> 1; " 3+5 / 2 " -> 5

Approach: One pass with a stack of signed terms. Remember the
pending operator; when a number finishes, apply the pending
operator: + and - push the signed number, * and / fold it into the
stack top immediately (they bind tighter). The answer is the stack
sum. Truncation toward zero uses int(a / b) semantics via abs
division so negatives never floor.

Time Complexity: O(n)
Space Complexity: O(n) worst case for the term stack
"""

from __future__ import annotations


def calculate(s: str) -> int:
    """Evaluate an expression with + - * / and no parentheses."""
    stack: list[int] = []
    number = 0
    operator = "+"
    seen_digit = False
    for i, char in enumerate(s):
        if char.isdigit():
            number = number * 10 + int(char)
            seen_digit = True
        if char in "+-*/" or i == len(s) - 1:
            if char in "+-*/" and not seen_digit and operator != "+":
                raise ValueError("malformed expression")
            if operator == "+":
                stack.append(number)
            elif operator == "-":
                stack.append(-number)
            elif operator == "*":
                stack.append(stack.pop() * number)
            else:  # "/"
                if number == 0:
                    raise ZeroDivisionError("division by zero")
                top = stack.pop()
                stack.append(abs(top) // abs(number)
                             * (1 if (top < 0) == (number < 0) else -1))
            operator = char if char in "+-*/" else operator
            number = 0
            seen_digit = False
    if not stack:
        raise ValueError("empty expression")
    return sum(stack)


if __name__ == "__main__":
    assert calculate("3+2*2") == 7
    assert calculate(" 3/2 ") == 1
    assert calculate(" 3+5 / 2 ") == 5
    assert calculate("42") == 42
    assert calculate("14-3/2") == 13
    assert calculate("0-7/2") == -3  # truncates toward zero
    print("basic_calculator_ii: OK")
