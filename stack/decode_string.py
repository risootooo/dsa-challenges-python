"""
Problem: Decode String
Given an encoded string, return its decoded string. The encoding rule is
k[encoded_string], where the encoded_string inside the square brackets is
repeated exactly k times. k is a positive integer, encodings may nest, and
the input is always well-formed.
Example: "3[a]2[bc]" -> "aaabcbc"; "3[a2[c]]" -> "accaccacc";
         "2[abc]3[cd]ef" -> "abcabccdcdcdef"

Approach: One pass with two stacks — counts and built strings. Digits
accumulate into the current repeat count (multi-digit counts included).
On '[' push the count and the string built so far, then start fresh; on
']' pop both, repeat the current segment count times, and append it to the
restored string. Letters simply extend the current segment.

Time Complexity: O(n * max_k) in output size
Space Complexity: O(n) in output size
"""

from __future__ import annotations


def decode_string(s: str) -> str:
    """Return the decoded form of the encoded string ``s``."""
    counts: list[int] = []
    strings: list[str] = []
    current: list[str] = []
    number = 0
    for ch in s:
        if ch.isdigit():
            number = number * 10 + int(ch)
        elif ch == "[":
            counts.append(number)
            strings.append("".join(current))
            current = []
            number = 0
        elif ch == "]":
            repeat = counts.pop()
            prefix = strings.pop()
            current = [prefix + "".join(current) * repeat]
        else:
            current.append(ch)
    return "".join(current)


if __name__ == "__main__":
    assert decode_string("3[a]2[bc]") == "aaabcbc"
    assert decode_string("3[a2[c]]") == "accaccacc"
    assert decode_string("2[abc]3[cd]ef") == "abcabccdcdcdef"
    assert decode_string("abc3[cd]xyz") == "abccdcdcdxyz"
    # Multi-digit count and deeper nesting
    assert decode_string("10[a]") == "a" * 10
    assert decode_string("2[2[b]c]") == "bbcbbc"
    # Edge cases: empty input, no encoding, single character
    assert decode_string("") == ""
    assert decode_string("abc") == "abc"
    assert decode_string("a") == "a"
    assert decode_string("1[x]") == "x"
    print("decode_string: OK")
