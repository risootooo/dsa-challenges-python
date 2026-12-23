"""
Problem: Replace Words
Given a dictionary of roots and a sentence, replace every word in
the sentence with the shortest root in the dictionary that is a
prefix of it. Words with no matching root stay unchanged.

Example: dictionary=["cat","bat","rat"],
sentence="the cattle was rattled by the battery"
-> "the cat was rat by the bat"

Approach: Insert all roots into a trie, marking terminal nodes.
For each word, walk the trie character by character and stop at
the first terminal node met — that is the shortest matching root,
because the walk visits prefixes in increasing length. If the walk
falls off the trie, keep the original word.

Time Complexity: O(total root chars + total sentence chars)
Space Complexity: O(total root chars)
"""

from __future__ import annotations


class _TrieNode:
    __slots__ = ("children", "is_root")

    def __init__(self) -> None:
        self.children: dict[str, _TrieNode] = {}
        self.is_root = False


def replace_words(dictionary: list[str], sentence: str) -> str:
    """Replace each word by its shortest dictionary root prefix."""
    trie = _TrieNode()
    for root in dictionary:
        node = trie
        for char in root:
            node = node.children.setdefault(char, _TrieNode())
        node.is_root = True

    def shortest_root(word: str) -> str:
        node = trie
        for i, char in enumerate(word):
            if char not in node.children:
                return word
            node = node.children[char]
            if node.is_root:
                return word[: i + 1]
        return word

    if not sentence:
        return sentence
    return " ".join(shortest_root(word) for word in sentence.split(" "))


if __name__ == "__main__":
    assert replace_words(
        ["cat", "bat", "rat"],
        "the cattle was rattled by the battery",
    ) == "the cat was rat by the bat"
    assert replace_words(["a", "b", "c"], "aadsfasf absbs bbab cadsfafs") \
        == "a a b c"
    assert replace_words([], "nothing changes") == "nothing changes"
    assert replace_words(["cat"], "") == ""
    assert replace_words(["catt", "cat"], "cattle") == "cat"
    print("replace_words: OK")
