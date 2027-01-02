"""Tests for the DSA solutions in this repository.

Modules are loaded directly from their file paths so the tests run
regardless of package/import configuration:

    python -m pytest -q
"""

from __future__ import annotations

import importlib.util
import sys
from pathlib import Path
from types import ModuleType

ROOT = Path(__file__).resolve().parents[1]


def load(relative_path: str) -> ModuleType:
    """Load a solution module from its path relative to the repo root."""
    path = ROOT / relative_path
    name = path.stem
    spec = importlib.util.spec_from_file_location(name, path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module
    spec.loader.exec_module(module)
    return module


# --- Arrays ---------------------------------------------------------------

def test_max_subarray():
    mod = load("arrays/max_subarray.py")
    assert mod.max_subarray([-2, 1, -3, 4, -1, 2, 1, -5, 4]) == 6
    assert mod.max_subarray([1]) == 1
    assert mod.max_subarray([5, 4, -1, 7, 8]) == 23
    assert mod.max_subarray([-1, -2]) == -1


def test_product_except_self():
    mod = load("arrays/product_except_self.py")
    assert mod.product_except_self([1, 2, 3, 4]) == [24, 12, 8, 6]
    assert mod.product_except_self([-1, 1, 0, -3, 3]) == [0, 0, 9, 0, 0]


def test_rotate_array():
    mod = load("arrays/rotate_array.py")
    data = [1, 2, 3, 4, 5, 6, 7]
    mod.rotate(data, 3)
    assert data == [5, 6, 7, 1, 2, 3, 4]
    data2 = [-1, -100, 3, 99]
    mod.rotate(data2, 2)
    assert data2 == [3, 99, -1, -100]


def test_best_time_to_buy_and_sell_stock():
    mod = load("arrays/best_time_to_buy_and_sell_stock.py")
    assert mod.max_profit([7, 1, 5, 3, 6, 4]) == 5
    assert mod.max_profit([7, 6, 4, 3, 1]) == 0
    assert mod.max_profit([]) == 0


# --- Strings ---------------------------------------------------------------

def test_valid_anagram():
    mod = load("strings/valid_anagram.py")
    assert mod.is_anagram("anagram", "nagaram") is True
    assert mod.is_anagram("rat", "car") is False
    assert mod.is_anagram("", "") is True


def test_longest_common_prefix():
    mod = load("strings/longest_common_prefix.py")
    assert mod.longest_common_prefix(["flower", "flow", "flight"]) == "fl"
    assert mod.longest_common_prefix(["dog", "racecar", "car"]) == ""
    assert mod.longest_common_prefix([]) == ""


def test_reverse_words():
    mod = load("strings/reverse_words_in_a_string.py")
    assert mod.reverse_words("the sky is blue") == "blue is sky the"
    assert mod.reverse_words("  hello world  ") == "world hello"
    assert mod.reverse_words("a good   example") == "example good a"


# --- Hash maps -------------------------------------------------------------

def test_two_sum():
    mod = load("hashmaps/two_sum.py")
    assert mod.two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert mod.two_sum([3, 2, 4], 6) == [1, 2]
    assert mod.two_sum([3, 3], 6) == [0, 1]


def test_group_anagrams():
    mod = load("hashmaps/group_anagrams.py")
    result = {frozenset(g) for g in mod.group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])}
    assert result == {
        frozenset({"eat", "tea", "ate"}),
        frozenset({"tan", "nat"}),
        frozenset({"bat"}),
    }
    assert mod.group_anagrams([]) == []


# --- Two pointers ----------------------------------------------------------

def test_valid_palindrome():
    mod = load("two_pointers/valid_palindrome.py")
    assert mod.is_palindrome("A man, a plan, a canal: Panama") is True
    assert mod.is_palindrome("race a car") is False
    assert mod.is_palindrome(" ") is True


def test_container_with_most_water():
    mod = load("two_pointers/container_with_most_water.py")
    assert mod.max_area([1, 8, 6, 2, 5, 4, 8, 3, 7]) == 49
    assert mod.max_area([1, 1]) == 1


def test_three_sum():
    mod = load("two_pointers/three_sum.py")
    assert mod.three_sum([-1, 0, 1, 2, -1, -4]) == [[-1, -1, 2], [-1, 0, 1]]
    assert mod.three_sum([0, 1, 1]) == []
    assert mod.three_sum([0, 0, 0]) == [[0, 0, 0]]


# --- Sliding window --------------------------------------------------------

def test_longest_substring_without_repeating():
    mod = load("sliding_window/longest_substring_without_repeating.py")
    assert mod.length_of_longest_substring("abcabcbb") == 3
    assert mod.length_of_longest_substring("bbbbb") == 1
    assert mod.length_of_longest_substring("pwwkew") == 3
    assert mod.length_of_longest_substring("") == 0


def test_minimum_window_substring():
    mod = load("sliding_window/minimum_window_substring.py")
    assert mod.min_window("ADOBECODEBANC", "ABC") == "BANC"
    assert mod.min_window("a", "a") == "a"
    assert mod.min_window("a", "aa") == ""


# --- Binary search ---------------------------------------------------------

def test_binary_search():
    mod = load("binary_search/binary_search.py")
    assert mod.binary_search([-1, 0, 3, 5, 9, 12], 9) == 4
    assert mod.binary_search([-1, 0, 3, 5, 9, 12], 2) == -1
    assert mod.binary_search([5], 5) == 0


def test_search_in_rotated_sorted_array():
    mod = load("binary_search/search_in_rotated_sorted_array.py")
    assert mod.search_rotated([4, 5, 6, 7, 0, 1, 2], 0) == 4
    assert mod.search_rotated([4, 5, 6, 7, 0, 1, 2], 3) == -1
    assert mod.search_rotated([1], 0) == -1


# --- Stack -----------------------------------------------------------------

def test_valid_parentheses():
    mod = load("stack/valid_parentheses.py")
    assert mod.is_valid_parentheses("()") is True
    assert mod.is_valid_parentheses("()[]{}") is True
    assert mod.is_valid_parentheses("(]") is False
    assert mod.is_valid_parentheses("([{}])") is True


def test_daily_temperatures():
    mod = load("stack/daily_temperatures.py")
    assert mod.daily_temperatures([73, 74, 75, 71, 69, 72, 76, 73]) == [1, 1, 4, 2, 1, 1, 0, 0]
    assert mod.daily_temperatures([30, 40, 50, 60]) == [1, 1, 1, 0]


# --- Linked list -----------------------------------------------------------

def test_reverse_linked_list():
    mod = load("linked_list/reverse_linked_list.py")
    assert mod.list_to_array(mod.reverse_list(mod.build_list([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert mod.list_to_array(mod.reverse_list(mod.build_list([]))) == []
    assert mod.list_to_array(mod.reverse_list(mod.build_list([1]))) == [1]


def test_merge_two_sorted_lists():
    mod = load("linked_list/merge_two_sorted_lists.py")
    merged = mod.merge_two_lists(mod.build_list([1, 2, 4]), mod.build_list([1, 3, 4]))
    assert mod.list_to_array(merged) == [1, 1, 2, 3, 4, 4]
    assert mod.list_to_array(mod.merge_two_lists(mod.build_list([]), mod.build_list([0]))) == [0]


# --- Trees -----------------------------------------------------------------

def _sample_tree(mod):
    return mod.TreeNode(3, mod.TreeNode(9), mod.TreeNode(20, mod.TreeNode(15), mod.TreeNode(7)))


def test_maximum_depth_of_binary_tree():
    mod = load("trees/maximum_depth_of_binary_tree.py")
    tree = _sample_tree(mod)
    assert mod.max_depth(tree) == 3
    assert mod.max_depth_bfs(tree) == 3
    assert mod.max_depth(None) == 0


def test_invert_binary_tree():
    mod = load("trees/invert_binary_tree.py")
    tree = mod.TreeNode(4, mod.TreeNode(2, mod.TreeNode(1), mod.TreeNode(3)),
                           mod.TreeNode(7, mod.TreeNode(6), mod.TreeNode(9)))
    inverted = mod.invert_tree(tree)
    assert inverted.left.val == 7 and inverted.right.val == 2
    assert inverted.left.left.val == 9 and inverted.right.right.val == 1
    assert mod.invert_tree(None) is None


def test_binary_tree_level_order_traversal():
    mod = load("trees/binary_tree_level_order_traversal.py")
    tree = _sample_tree(mod)
    assert mod.level_order(tree) == [[3], [9, 20], [15, 7]]
    assert mod.level_order(None) == []


# --- Graphs ----------------------------------------------------------------

def test_number_of_islands():
    mod = load("graphs/number_of_islands.py")
    grid = [
        ["1", "1", "0", "0", "0"],
        ["1", "1", "0", "0", "0"],
        ["0", "0", "1", "0", "0"],
        ["0", "0", "0", "1", "1"],
    ]
    assert mod.num_islands(grid) == 3
    assert mod.num_islands([["0", "0"], ["0", "0"]]) == 0
    # Input must not be mutated
    assert grid[0][0] == "1"


def test_flood_fill():
    mod = load("graphs/flood_fill.py")
    image = [[1, 1, 1], [1, 1, 0], [1, 0, 1]]
    assert mod.flood_fill(image, 1, 1, 2) == [[2, 2, 2], [2, 2, 0], [2, 0, 1]]
    assert image == [[1, 1, 1], [1, 1, 0], [1, 0, 1]]


def test_clone_graph():
    mod = load("graphs/clone_graph.py")
    assert mod.clone_graph(None) is None
    n1, n2, n3, n4 = mod.Node(1), mod.Node(2), mod.Node(3), mod.Node(4)
    n1.neighbors, n2.neighbors = [n2, n4], [n1, n3]
    n3.neighbors, n4.neighbors = [n2, n4], [n1, n3]
    copy_root = mod.clone_graph(n1)
    # Same structure, brand-new objects
    assert copy_root is not n1 and copy_root.val == 1
    assert sorted(n.val for n in copy_root.neighbors) == [2, 4]
    copied_two = next(n for n in copy_root.neighbors if n.val == 2)
    assert copied_two is not n2
    assert sorted(n.val for n in copied_two.neighbors) == [1, 3]
    # Deep copy: mutating the clone leaves the original untouched
    copied_two.val = 99
    assert n2.val == 2


# --- Heap ------------------------------------------------------------------

def test_kth_largest_element():
    mod = load("heap/kth_largest_element.py")
    assert mod.find_kth_largest([3, 2, 1, 5, 6, 4], 2) == 5
    assert mod.find_kth_largest([3, 2, 3, 1, 2, 4, 5, 5, 6], 4) == 4


def test_top_k_frequent_elements():
    mod = load("heap/top_k_frequent_elements.py")
    assert set(mod.top_k_frequent([1, 1, 1, 2, 2, 3], 2)) == {1, 2}
    assert mod.top_k_frequent([1], 1) == [1]


# --- Dynamic programming ---------------------------------------------------

def test_climbing_stairs():
    mod = load("dynamic_programming/climbing_stairs.py")
    assert mod.climb_stairs(2) == 2
    assert mod.climb_stairs(3) == 3
    assert mod.climb_stairs(5) == 8


def test_coin_change():
    mod = load("dynamic_programming/coin_change.py")
    assert mod.coin_change([1, 2, 5], 11) == 3
    assert mod.coin_change([2], 3) == -1
    assert mod.coin_change([1], 0) == 0


def test_house_robber():
    mod = load("dynamic_programming/house_robber.py")
    assert mod.rob([1, 2, 3, 1]) == 4
    assert mod.rob([2, 7, 9, 3, 1]) == 12
    assert mod.rob([]) == 0


def test_longest_common_subsequence():
    mod = load("dynamic_programming/longest_common_subsequence.py")
    assert mod.longest_common_subsequence("abcde", "ace") == 3
    assert mod.longest_common_subsequence("abc", "def") == 0
    assert mod.longest_common_subsequence("abc", "abc") == 3
    assert mod.longest_common_subsequence("", "abc") == 0
    assert mod.longest_common_subsequence("AGGTAB", "GXTXAYB") == 4
    # Reconstruction returns a real common subsequence of optimal length
    sub = mod.lcs_string("abcde", "ace")
    assert sub == "ace"
    sub2 = mod.lcs_string("AGGTAB", "GXTXAYB")
    assert len(sub2) == 4
    it = iter("AGGTAB")
    assert all(ch in it for ch in sub2)  # subsequence of text1, in order


def test_validate_binary_search_tree():
    mod = load("trees/validate_binary_search_tree.py")
    assert mod.is_valid_bst(mod.TreeNode(2, mod.TreeNode(1), mod.TreeNode(3))) is True
    invalid = mod.TreeNode(5, mod.TreeNode(1), mod.TreeNode(4, mod.TreeNode(3), mod.TreeNode(6)))
    assert mod.is_valid_bst(invalid) is False
    # Equal values are not allowed on either side (strict ordering)
    assert mod.is_valid_bst(mod.TreeNode(2, mod.TreeNode(2))) is False
    assert mod.is_valid_bst(mod.TreeNode(2, None, mod.TreeNode(2))) is False
    # A node valid against its parent but violating an ancestor's bound
    tricky = mod.TreeNode(10, mod.TreeNode(5), mod.TreeNode(15, mod.TreeNode(6), mod.TreeNode(20)))
    assert mod.is_valid_bst(tricky) is False
    assert mod.is_valid_bst(None) is True
    assert mod.is_valid_bst(mod.TreeNode(1)) is True


def test_search_a_2d_matrix():
    mod = load("binary_search/search_a_2d_matrix.py")
    grid = [[1, 3, 5, 7], [10, 11, 16, 20], [23, 30, 34, 60]]
    assert mod.search_matrix(grid, 3) is True
    assert mod.search_matrix(grid, 13) is False
    assert mod.search_matrix(grid, 1) is True
    assert mod.search_matrix(grid, 60) is True
    assert mod.search_matrix(grid, 0) is False
    assert mod.search_matrix(grid, 61) is False
    assert mod.search_matrix([[1]], 1) is True
    assert mod.search_matrix([[1]], 2) is False
    assert mod.search_matrix([], 1) is False
    assert mod.search_matrix([[]], 1) is False


def test_rotting_oranges():
    mod = load("graphs/rotting_oranges.py")
    grid = [[2, 1, 1], [1, 1, 0], [0, 1, 1]]
    assert mod.oranges_rotting(grid) == 4
    # Input must not be mutated
    assert grid == [[2, 1, 1], [1, 1, 0], [0, 1, 1]]
    # A fresh orange walled off by empties can never rot
    assert mod.oranges_rotting([[2, 1, 1], [0, 1, 1], [1, 0, 1]]) == -1
    assert mod.oranges_rotting([[0, 2]]) == 0
    assert mod.oranges_rotting([[1]]) == -1
    assert mod.oranges_rotting([[2]]) == 0
    assert mod.oranges_rotting([[0]]) == 0
    assert mod.oranges_rotting([]) == 0
    assert mod.oranges_rotting([[2, 1], [1, 1]]) == 2


def test_decode_ways():
    mod = load("dynamic_programming/decode_ways.py")
    assert mod.num_decodings("12") == 2
    assert mod.num_decodings("226") == 3
    assert mod.num_decodings("11106") == 2
    assert mod.num_decodings("10") == 1
    assert mod.num_decodings("27") == 1
    assert mod.num_decodings("1") == 1
    # No-solution / invalid encodings
    assert mod.num_decodings("06") == 0
    assert mod.num_decodings("0") == 0
    assert mod.num_decodings("100") == 0
    assert mod.num_decodings("") == 0


def test_course_schedule_ii():
    mod = load("advanced_graphs/course_schedule_ii.py")

    def is_valid(order, n, prereqs):
        if len(order) != n or sorted(order) != list(range(n)):
            return False
        pos = {c: i for i, c in enumerate(order)}
        return all(pos[b] < pos[a] for a, b in prereqs)

    prereqs = [[1, 0], [2, 0], [3, 1], [3, 2]]
    assert is_valid(mod.find_order(4, prereqs), 4, prereqs)
    assert mod.find_order(2, [[1, 0]]) == [0, 1]
    # No-solution: a cycle yields an empty list, never a partial order
    assert mod.find_order(2, [[1, 0], [0, 1]]) == []
    assert mod.find_order(3, [[0, 1], [1, 2], [2, 0]]) == []
    # Edge cases: no prerequisites, single course, no courses
    assert is_valid(mod.find_order(3, []), 3, [])
    assert mod.find_order(1, []) == [0]
    assert mod.find_order(0, []) == []


def test_pacific_atlantic_water_flow():
    mod = load("graphs/pacific_atlantic_water_flow.py")
    heights = [
        [1, 2, 2, 3, 5],
        [3, 2, 3, 4, 4],
        [2, 4, 5, 3, 1],
        [6, 7, 1, 4, 5],
        [5, 1, 1, 2, 4],
    ]
    assert mod.pacific_atlantic(heights) == [
        [0, 4],
        [1, 3],
        [1, 4],
        [2, 2],
        [3, 0],
        [3, 1],
        [4, 0],
    ]
    # Single cell touches both oceans; a flat plateau drains everywhere
    assert mod.pacific_atlantic([[1]]) == [[0, 0]]
    assert mod.pacific_atlantic([[1, 1], [1, 1]]) == [[0, 0], [0, 1], [1, 0], [1, 1]]
    # Strictly rising towards the Atlantic corner: only that corner
    # and the Pacific borders that can climb to it qualify
    assert mod.pacific_atlantic([[2, 1], [1, 2]]) == [[0, 0], [0, 1], [1, 0], [1, 1]]
    assert mod.pacific_atlantic([]) == []
    assert mod.pacific_atlantic([[]]) == []


def test_lowest_common_ancestor():
    mod = load("trees/lowest_common_ancestor.py")
    n7, n4 = mod.TreeNode(7), mod.TreeNode(4)
    n6, n2 = mod.TreeNode(6), mod.TreeNode(2, n7, n4)
    n5, n1 = mod.TreeNode(5, n6, n2), mod.TreeNode(1, mod.TreeNode(0), mod.TreeNode(8))
    root = mod.TreeNode(3, n5, n1)
    assert mod.lowest_common_ancestor(root, n5, n1) is root
    # A node is its own descendant: ancestor on the path wins
    assert mod.lowest_common_ancestor(root, n5, n4) is n5
    assert mod.lowest_common_ancestor(root, n7, n4) is n2
    assert mod.lowest_common_ancestor(root, n6, n4) is n5
    assert mod.lowest_common_ancestor(root, root, n4) is root
    # Edge cases: empty tree, same node twice, single-node tree
    assert mod.lowest_common_ancestor(None, n5, n1) is None
    assert mod.lowest_common_ancestor(root, n5, n5) is n5
    solo = mod.TreeNode(1)
    assert mod.lowest_common_ancestor(solo, solo, solo) is solo


def test_binary_tree_right_side_view():
    mod = load("trees/binary_tree_right_side_view.py")
    tree = mod.TreeNode(
        1,
        mod.TreeNode(2, None, mod.TreeNode(5)),
        mod.TreeNode(3, None, mod.TreeNode(4)),
    )
    assert mod.right_side_view(tree) == [1, 3, 4]
    assert mod.right_side_view(mod.TreeNode(1, None, mod.TreeNode(3))) == [1, 3]
    # A deeper left subtree shows through where the right side ends
    deep_left = mod.TreeNode(1, mod.TreeNode(2, mod.TreeNode(4)), mod.TreeNode(3))
    assert mod.right_side_view(deep_left) == [1, 3, 4]
    # Edge cases: empty tree, single node, left spine only
    assert mod.right_side_view(None) == []
    assert mod.right_side_view(mod.TreeNode(1)) == [1]
    spine = mod.TreeNode(1, mod.TreeNode(2, mod.TreeNode(3)))
    assert mod.right_side_view(spine) == [1, 2, 3]


# --- Intervals -------------------------------------------------------------

def test_merge_intervals():
    mod = load("intervals/merge_intervals.py")
    assert mod.merge_intervals([[1, 3], [2, 6], [8, 10], [15, 18]]) == [
        [1, 6],
        [8, 10],
        [15, 18],
    ]
    # Touching endpoints merge
    assert mod.merge_intervals([[1, 4], [4, 5]]) == [[1, 5]]
    # Unsorted input comes back sorted; nested intervals are absorbed
    assert mod.merge_intervals([[8, 10], [1, 3], [2, 6]]) == [[1, 6], [8, 10]]
    assert mod.merge_intervals([[1, 10], [2, 3], [4, 5]]) == [[1, 10]]
    assert mod.merge_intervals([[1, 4], [5, 6]]) == [[1, 4], [5, 6]]
    # Edge cases: single interval, empty input
    assert mod.merge_intervals([[1, 4]]) == [[1, 4]]
    assert mod.merge_intervals([]) == []
    # Input must not be mutated
    data = [[2, 6], [1, 3]]
    mod.merge_intervals(data)
    assert data == [[2, 6], [1, 3]]


# --- Backtracking ----------------------------------------------------------

def test_combination_sum():
    mod = load("backtracking/combination_sum.py")
    assert mod.combination_sum([2, 3, 6, 7], 7) == [[2, 2, 3], [7]]
    assert mod.combination_sum([2, 3, 5], 8) == [[2, 2, 2, 2], [2, 3, 3], [3, 5]]
    # Input order does not change the combinations produced
    assert mod.combination_sum([7, 2, 6, 3], 7) == [[2, 2, 3], [7]]
    # No-solution: no combination reaches the target
    assert mod.combination_sum([2], 1) == []
    assert mod.combination_sum([4, 6], 5) == []
    # Edge cases: single exact candidate, empty candidates, zero target
    assert mod.combination_sum([5], 5) == [[5]]
    assert mod.combination_sum([], 5) == []
    assert mod.combination_sum([2, 3], 0) == [[]]


def test_insert_interval():
    mod = load("intervals/insert_interval.py")
    assert mod.insert_interval([[1, 3], [6, 9]], [2, 5]) == [[1, 5], [6, 9]]
    assert mod.insert_interval(
        [[1, 2], [3, 5], [6, 7], [8, 10], [12, 16]], [4, 8]
    ) == [[1, 2], [3, 10], [12, 16]]
    # Disjoint inserts at the head, middle and tail keep the sort order
    assert mod.insert_interval([[3, 4], [6, 7]], [1, 2]) == [[1, 2], [3, 4], [6, 7]]
    assert mod.insert_interval([[1, 2], [6, 7]], [3, 4]) == [[1, 2], [3, 4], [6, 7]]
    assert mod.insert_interval([[1, 2], [3, 4]], [6, 7]) == [[1, 2], [3, 4], [6, 7]]
    # Touching endpoints merge; a covering interval absorbs everything
    assert mod.insert_interval([[1, 3], [5, 7]], [3, 5]) == [[1, 7]]
    assert mod.insert_interval([[2, 3], [5, 6]], [1, 10]) == [[1, 10]]
    # Edge cases: empty list, single interval
    assert mod.insert_interval([], [5, 7]) == [[5, 7]]
    assert mod.insert_interval([[1, 2]], [3, 4]) == [[1, 2], [3, 4]]
    # Inputs must not be mutated
    data, new = [[1, 3], [6, 9]], [2, 5]
    mod.insert_interval(data, new)
    assert data == [[1, 3], [6, 9]] and new == [2, 5]


def test_word_search():
    mod = load("backtracking/word_search.py")
    sample = [
        ["A", "B", "C", "E"],
        ["S", "F", "C", "S"],
        ["A", "D", "E", "E"],
    ]
    assert mod.exist([row[:] for row in sample], "ABCCED") is True
    assert mod.exist([row[:] for row in sample], "SEE") is True
    # No-solution: a cell cannot be reused within one word
    assert mod.exist([row[:] for row in sample], "ABCB") is False
    # Board is restored after the search
    board = [row[:] for row in sample]
    mod.exist(board, "ABCCED")
    assert board == sample
    # Edge cases: single cell, empty board, empty word, word longer than grid
    assert mod.exist([["a"]], "a") is True
    assert mod.exist([["a"]], "b") is False
    assert mod.exist([], "a") is False
    assert mod.exist([[]], "a") is False
    assert mod.exist([["a"]], "") is False
    assert mod.exist([["a", "b"]], "abc") is False


def test_kth_smallest_in_bst():
    mod = load("trees/kth_smallest_in_bst.py")
    tree = mod.TreeNode(3, mod.TreeNode(1, None, mod.TreeNode(2)), mod.TreeNode(4))
    assert mod.kth_smallest(tree, 1) == 1
    assert mod.kth_smallest(tree, 2) == 2
    assert mod.kth_smallest(tree, 4) == 4
    larger = mod.TreeNode(
        5,
        mod.TreeNode(3, mod.TreeNode(2, mod.TreeNode(1)), mod.TreeNode(4)),
        mod.TreeNode(6),
    )
    assert mod.kth_smallest(larger, 3) == 3
    assert mod.kth_smallest(larger, 6) == 6
    # Edge cases: single node, left spine only
    assert mod.kth_smallest(mod.TreeNode(1), 1) == 1
    spine = mod.TreeNode(3, mod.TreeNode(2, mod.TreeNode(1)))
    assert mod.kth_smallest(spine, 3) == 3
    # Out-of-range k raises instead of returning a wrong value
    import pytest

    with pytest.raises(ValueError):
        mod.kth_smallest(None, 1)
    with pytest.raises(ValueError):
        mod.kth_smallest(tree, 0)
    with pytest.raises(ValueError):
        mod.kth_smallest(tree, 5)


def test_permutations():
    mod = load("backtracking/permutations.py")
    assert mod.permute([1, 2, 3]) == [
        [1, 2, 3],
        [1, 3, 2],
        [2, 1, 3],
        [2, 3, 1],
        [3, 1, 2],
        [3, 2, 1],
    ]
    assert mod.permute([0, 1]) == [[0, 1], [1, 0]]
    # Count check: 4 distinct values give 4! unique orderings
    perms = mod.permute([1, 2, 3, 4])
    assert len(perms) == 24 and len({tuple(p) for p in perms}) == 24
    # Edge cases: single element, empty input
    assert mod.permute([1]) == [[1]]
    assert mod.permute([]) == [[]]
    # Input order drives output order; input itself is not mutated
    data = [2, 1]
    assert mod.permute(data) == [[2, 1], [1, 2]]
    assert data == [2, 1]


def test_time_based_key_value_store():
    mod = load("design/time_based_key_value_store.py")
    store = mod.TimeMap()
    store.set("foo", "bar", 1)
    assert store.get("foo", 1) == "bar"
    assert store.get("foo", 3) == "bar"
    store.set("foo", "bar2", 4)
    assert store.get("foo", 4) == "bar2"
    assert store.get("foo", 5) == "bar2"
    # Before the first version, and for unknown keys, the result is ""
    assert store.get("foo", 0) == ""
    assert store.get("missing", 10) == ""
    # Keys are independent; an in-between timestamp floors to the prior set
    store.set("love", "high", 10)
    store.set("love", "low", 20)
    assert store.get("love", 15) == "high"
    assert store.get("love", 20) == "low"
    assert store.get("foo", 5) == "bar2"
    # A fresh store has nothing for any key
    assert mod.TimeMap().get("anything", 100) == ""


def test_task_scheduler():
    mod = load("heap/task_scheduler.py")
    assert mod.least_interval(["A", "A", "A", "B", "B", "B"], 2) == 8
    assert mod.least_interval(["A", "A", "A", "B", "B", "B"], 3) == 10
    assert mod.least_interval(["A", "C", "A", "B", "D", "B"], 1) == 6
    assert mod.least_interval(["A", "A", "B", "B", "C", "C"], 1) == 6
    # No cooling: every slot is work
    assert mod.least_interval(["A", "A", "A", "B", "B", "B"], 0) == 6
    # A single repeated task forces (count - 1) * (n + 1) + 1 slots
    assert mod.least_interval(["A", "A", "A"], 2) == 7
    assert mod.least_interval(["A", "A"], 2) == 4
    # Edge cases: empty input, single task
    assert mod.least_interval([], 2) == 0
    assert mod.least_interval(["A"], 5) == 1


def test_rotate_image():
    mod = load("arrays/rotate_image.py")
    data = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
    mod.rotate_image(data)
    assert data == [[7, 4, 1], [8, 5, 2], [9, 6, 3]]
    larger = [[5, 1, 9, 11], [2, 4, 8, 10], [13, 3, 6, 7], [15, 14, 12, 16]]
    mod.rotate_image(larger)
    assert larger == [[15, 13, 2, 5], [14, 3, 4, 1], [12, 6, 8, 9], [16, 7, 10, 11]]
    # Rotating four times restores the original matrix
    spun = [[1, 2], [3, 4]]
    for _ in range(4):
        mod.rotate_image(spun)
    assert spun == [[1, 2], [3, 4]]
    # Edge cases: empty matrix, single cell
    empty = []
    mod.rotate_image(empty)
    assert empty == []
    single = [[1]]
    mod.rotate_image(single)
    assert single == [[1]]


def test_meeting_rooms():
    mod = load("intervals/meeting_rooms.py")
    assert mod.can_attend_meetings([[0, 30], [5, 10], [15, 20]]) is False
    assert mod.can_attend_meetings([[7, 10], [2, 4]]) is True
    # Touching endpoints do not overlap
    assert mod.can_attend_meetings([[0, 5], [5, 10], [10, 15]]) is True
    # Unsorted input; a fully nested meeting still overlaps
    assert mod.can_attend_meetings([[15, 20], [0, 30]]) is False
    assert mod.can_attend_meetings([[1, 10], [2, 3]]) is False
    # Edge cases: empty input, single meeting
    assert mod.can_attend_meetings([]) is True
    assert mod.can_attend_meetings([[1, 4]]) is True
    # Input must not be mutated
    data = [[7, 10], [2, 4]]
    mod.can_attend_meetings(data)
    assert data == [[7, 10], [2, 4]]


def test_spiral_matrix():
    mod = load("arrays/spiral_matrix.py")
    assert mod.spiral_order([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [1, 2, 3, 6, 9, 8, 7, 4, 5]
    assert mod.spiral_order([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]]) == [
        1, 2, 3, 4, 8, 12, 11, 10, 9, 5, 6, 7,
    ]
    assert mod.spiral_order([[1, 2], [3, 4], [5, 6]]) == [1, 2, 4, 6, 5, 3]
    assert mod.spiral_order([[1, 2, 3]]) == [1, 2, 3]
    assert mod.spiral_order([[1], [2], [3]]) == [1, 2, 3]
    # Edge cases: empty matrix, empty row, single cell
    assert mod.spiral_order([]) == []
    assert mod.spiral_order([[]]) == []
    assert mod.spiral_order([[7]]) == [7]
    # Input must not be mutated
    data = [[1, 2], [3, 4]]
    mod.spiral_order(data)
    assert data == [[1, 2], [3, 4]]


def test_set_matrix_zeroes():
    mod = load("arrays/set_matrix_zeroes.py")
    data = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    mod.set_zeroes(data)
    assert data == [[1, 0, 1], [0, 0, 0], [1, 0, 1]]
    larger = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
    mod.set_zeroes(larger)
    assert larger == [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]
    # No zeroes: matrix is unchanged
    clean = [[1, 2], [3, 4]]
    mod.set_zeroes(clean)
    assert clean == [[1, 2], [3, 4]]
    # Zero in the first row / first column only
    edge = [[0, 2], [3, 4]]
    mod.set_zeroes(edge)
    assert edge == [[0, 0], [0, 4]]
    # Edge cases: empty matrix, single cell (zero and non-zero)
    empty = []
    mod.set_zeroes(empty)
    assert empty == []
    single = [[0]]
    mod.set_zeroes(single)
    assert single == [[0]]
    one = [[5]]
    mod.set_zeroes(one)
    assert one == [[5]]


def test_subsets():
    mod = load("backtracking/subsets.py")
    assert mod.subsets([1, 2, 3]) == [
        [], [1], [1, 2], [1, 2, 3], [1, 3], [2], [2, 3], [3],
    ]
    assert mod.subsets([0]) == [[], [0]]
    # Count check: n distinct values give exactly 2^n subsets, no duplicates
    result = mod.subsets([1, 2, 3, 4])
    assert len(result) == 16
    assert len({tuple(s) for s in result}) == 16
    # Edge cases: empty input, single element
    assert mod.subsets([]) == [[]]
    assert mod.subsets([5]) == [[], [5]]
    # Input must not be mutated
    data = [2, 1]
    assert mod.subsets(data) == [[], [2], [2, 1], [1]]
    assert data == [2, 1]


def test_partition_equal_subset_sum():
    mod = load("advanced_dp/partition_equal_subset_sum.py")
    assert mod.can_partition([1, 5, 11, 5]) is True
    assert mod.can_partition([1, 2, 3, 5]) is False
    assert mod.can_partition([1, 2, 5]) is False
    assert mod.can_partition([2, 2, 3, 5]) is False
    assert mod.can_partition([3, 3, 3, 4, 5]) is True
    # Odd total can never be partitioned
    assert mod.can_partition([1, 2, 4]) is False
    # Edge cases: empty input, single element, two equal elements
    assert mod.can_partition([]) is True
    assert mod.can_partition([100]) is False
    assert mod.can_partition([1, 1]) is True
    assert mod.can_partition([2, 2]) is True


def test_generate_parentheses():
    mod = load("backtracking/generate_parentheses.py")
    assert mod.generate_parenthesis(3) == ["((()))", "(()())", "(())()", "()(())", "()()()"]
    assert mod.generate_parenthesis(1) == ["()"]
    assert mod.generate_parenthesis(2) == ["(())", "()()"]
    # Count is the nth Catalan number; every result is balanced and unique
    result4 = mod.generate_parenthesis(4)
    assert len(result4) == 14
    assert len(set(result4)) == 14
    assert all(len(s) == 8 for s in result4)
    # Edge cases: zero pairs, negative input
    assert mod.generate_parenthesis(0) == [""]
    assert mod.generate_parenthesis(-1) == []


def test_koko_eating_bananas():
    mod = load("binary_search/koko_eating_bananas.py")
    assert mod.min_eating_speed([3, 6, 7, 11], 8) == 4
    assert mod.min_eating_speed([30, 11, 23, 4, 20], 5) == 30
    assert mod.min_eating_speed([30, 11, 23, 4, 20], 6) == 23
    assert mod.min_eating_speed([1, 1, 1, 999999999], 10) == 142857143
    # Edge cases: empty input, single pile
    assert mod.min_eating_speed([], 5) == 0
    assert mod.min_eating_speed([5], 5) == 1
    assert mod.min_eating_speed([5], 1) == 5
    # No-solution: fewer hours than piles can never finish
    assert mod.min_eating_speed([3, 6, 7, 11], 3) == -1
    # Input must not be mutated
    data = [3, 6, 7, 11]
    mod.min_eating_speed(data, 8)
    assert data == [3, 6, 7, 11]


def test_non_overlapping_intervals():
    mod = load("intervals/non_overlapping_intervals.py")
    assert mod.erase_overlap_intervals([[1, 2], [2, 3], [3, 4], [1, 3]]) == 1
    assert mod.erase_overlap_intervals([[1, 2], [1, 2], [1, 2]]) == 2
    assert mod.erase_overlap_intervals([[1, 2], [2, 3]]) == 0
    assert mod.erase_overlap_intervals([[1, 100], [11, 22], [1, 11], [2, 12]]) == 2
    # Edge cases: empty input, single interval, touching endpoints
    assert mod.erase_overlap_intervals([]) == 0
    assert mod.erase_overlap_intervals([[1, 4]]) == 0
    assert mod.erase_overlap_intervals([[3, 4], [1, 2], [2, 3]]) == 0
    # Input must not be mutated
    data = [[2, 3], [1, 2]]
    mod.erase_overlap_intervals(data)
    assert data == [[2, 3], [1, 2]]


def test_longest_repeating_character_replacement():
    mod = load("sliding_window/longest_repeating_character_replacement.py")
    assert mod.character_replacement("ABAB", 2) == 4
    assert mod.character_replacement("AABABBA", 1) == 4
    assert mod.character_replacement("AAAA", 0) == 4
    assert mod.character_replacement("ABCDE", 1) == 2
    assert mod.character_replacement("BAAAB", 2) == 5
    # Edge cases: empty string, single character
    assert mod.character_replacement("", 3) == 0
    assert mod.character_replacement("A", 0) == 1
    # No-solution sentinel: a negative budget can never be satisfied
    assert mod.character_replacement("ABAB", -1) == -1


def test_diameter_of_binary_tree():
    mod = load("trees/diameter_of_binary_tree.py")
    tree = mod.TreeNode(
        1,
        mod.TreeNode(2, mod.TreeNode(4), mod.TreeNode(5)),
        mod.TreeNode(3),
    )
    assert mod.diameter_of_binary_tree(tree) == 3
    assert mod.diameter_of_binary_tree(mod.TreeNode(1, mod.TreeNode(2))) == 1
    # Longest path need not pass through the root
    skewed = mod.TreeNode(
        1,
        mod.TreeNode(
            2,
            mod.TreeNode(3, mod.TreeNode(4, mod.TreeNode(5))),
            mod.TreeNode(6),
        ),
    )
    assert mod.diameter_of_binary_tree(skewed) == 4
    # Edge cases: empty tree, single node, straight chain
    assert mod.diameter_of_binary_tree(None) == 0
    assert mod.diameter_of_binary_tree(mod.TreeNode(1)) == 0
    chain = mod.TreeNode(1, mod.TreeNode(2, mod.TreeNode(3, mod.TreeNode(4))))
    assert mod.diameter_of_binary_tree(chain) == 3


def test_unique_paths():
    mod = load("dynamic_programming/unique_paths.py")
    assert mod.unique_paths(3, 7) == 28
    assert mod.unique_paths(3, 2) == 3
    assert mod.unique_paths(3, 3) == 6
    # Symmetry: transposing the grid cannot change the count
    assert mod.unique_paths(7, 3) == 28
    assert mod.unique_paths(4, 4) == 20
    # Edge cases: single cell, single row/column, degenerate grids
    assert mod.unique_paths(1, 1) == 1
    assert mod.unique_paths(1, 10) == 1
    assert mod.unique_paths(10, 1) == 1
    assert mod.unique_paths(0, 5) == 0
    assert mod.unique_paths(5, 0) == 0
    assert mod.unique_paths(-2, 3) == 0


def test_longest_consecutive_sequence():
    mod = load("hashmaps/longest_consecutive_sequence.py")
    assert mod.longest_consecutive([100, 4, 200, 1, 3, 2]) == 4
    assert mod.longest_consecutive([0, 3, 7, 2, 5, 8, 4, 6, 0, 1]) == 9
    assert mod.longest_consecutive([1, 0, 1, 2]) == 3
    assert mod.longest_consecutive([9, 8, 7, 6, 5]) == 5
    # Edge cases: empty input, single element, duplicates, negatives
    assert mod.longest_consecutive([]) == 0
    assert mod.longest_consecutive([7]) == 1
    assert mod.longest_consecutive([5, 5, 5]) == 1
    assert mod.longest_consecutive([-3, -2, -1, 1, 2]) == 3
    # No-solution analogue: no two values are consecutive
    assert mod.longest_consecutive([10, 30, 50]) == 1
    # Input must not be mutated
    data = [100, 4, 200, 1, 3, 2]
    mod.longest_consecutive(data)
    assert data == [100, 4, 200, 1, 3, 2]


def test_find_minimum_in_rotated_sorted_array():
    mod = load("binary_search/find_minimum_in_rotated_sorted_array.py")
    assert mod.find_min([3, 4, 5, 1, 2]) == 1
    assert mod.find_min([4, 5, 6, 7, 0, 1, 2]) == 0
    assert mod.find_min([11, 13, 15, 17]) == 11
    assert mod.find_min([2, 3, 4, 5, 1]) == 1
    assert mod.find_min([-5, -2, 0, -10, -7]) == -10
    # Edge cases: empty input, single element, two elements
    assert mod.find_min([]) is None
    assert mod.find_min([1]) == 1
    assert mod.find_min([2, 1]) == 1
    assert mod.find_min([1, 2]) == 1
    # Input must not be mutated
    data = [4, 5, 6, 7, 0, 1, 2]
    mod.find_min(data)
    assert data == [4, 5, 6, 7, 0, 1, 2]


def test_word_ladder():
    mod = load("graphs/word_ladder.py")
    words = ["hot", "dot", "dog", "lot", "log", "cog"]
    assert mod.ladder_length("hit", "cog", words) == 5
    assert mod.ladder_length("hit", "cog", ["hot", "dot", "tog", "cog"]) == 0
    assert mod.ladder_length("a", "c", ["a", "b", "c"]) == 2
    assert mod.ladder_length("hot", "dog", ["hot", "dog", "dot"]) == 3
    # Edge cases: empty inputs, identical begin/end, end not in list
    assert mod.ladder_length("", "cog", ["cog"]) == 0
    assert mod.ladder_length("hit", "", ["hit"]) == 0
    assert mod.ladder_length("hit", "hit", ["hit"]) == 0
    assert mod.ladder_length("hit", "cog", []) == 0
    assert mod.ladder_length("hit", "cog", ["hot", "dot", "dog", "lot", "log"]) == 0
    # Input must not be mutated
    data = ["hot", "dot", "dog", "lot", "log", "cog"]
    mod.ladder_length("hit", "cog", data)
    assert data == ["hot", "dot", "dog", "lot", "log", "cog"]


def test_n_queens():
    mod = load("backtracking/n_queens.py")
    assert mod.solve_n_queens(4) == [
        [".Q..", "...Q", "Q...", "..Q."],
        ["..Q.", "Q...", "...Q", ".Q.."],
    ]
    assert mod.solve_n_queens(1) == [["Q"]]
    # No-solution cases: 2 and 3 queens can never be placed safely
    assert mod.solve_n_queens(2) == []
    assert mod.solve_n_queens(3) == []
    # Known solution counts
    assert len(mod.solve_n_queens(5)) == 10
    assert len(mod.solve_n_queens(6)) == 4
    # Every 5-queens solution is a valid, non-attacking placement
    for sol in mod.solve_n_queens(5):
        assert len(sol) == 5 and all(len(row) == 5 for row in sol)
        assert sum(row.count("Q") for row in sol) == 5
    # Edge cases: degenerate board sizes
    assert mod.solve_n_queens(0) == []
    assert mod.solve_n_queens(-3) == []


def test_trapping_rain_water():
    import pytest

    mod = load("two_pointers/trapping_rain_water.py")
    assert mod.trap([0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]) == 6
    assert mod.trap([4, 2, 0, 3, 2, 5]) == 9
    assert mod.trap([3, 0, 3]) == 3
    assert mod.trap([2, 0, 2]) == 2
    # No-solution analogue: monotonic or flat maps trap nothing
    assert mod.trap([1, 2, 3, 4]) == 0
    assert mod.trap([4, 3, 2, 1]) == 0
    assert mod.trap([2, 2, 2]) == 0
    # Edge cases: empty input, single bar
    assert mod.trap([]) == 0
    assert mod.trap([5]) == 0
    with pytest.raises(ValueError):
        mod.trap([1, -1, 2])
    # Input must not be mutated
    data = [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]
    mod.trap(data)
    assert data == [0, 1, 0, 2, 1, 0, 1, 3, 2, 1, 2, 1]


def test_largest_rectangle_in_histogram():
    import pytest

    mod = load("stack/largest_rectangle_in_histogram.py")
    assert mod.largest_rectangle_area([2, 1, 5, 6, 2, 3]) == 10
    assert mod.largest_rectangle_area([2, 4]) == 4
    assert mod.largest_rectangle_area([5, 5, 5]) == 15
    assert mod.largest_rectangle_area([1, 2, 3, 4, 5]) == 9
    assert mod.largest_rectangle_area([5, 4, 3, 2, 1]) == 9
    assert mod.largest_rectangle_area([6, 2, 5, 4, 5, 1, 6]) == 12
    # Edge cases: empty input, single bar, all zeroes
    assert mod.largest_rectangle_area([]) == 0
    assert mod.largest_rectangle_area([7]) == 7
    assert mod.largest_rectangle_area([0, 0, 0]) == 0
    with pytest.raises(ValueError):
        mod.largest_rectangle_area([2, -1])
    # Input must not be mutated
    data = [2, 1, 5, 6, 2, 3]
    mod.largest_rectangle_area(data)
    assert data == [2, 1, 5, 6, 2, 3]


def test_palindromic_substrings():
    mod = load("dynamic_programming/palindromic_substrings.py")
    assert mod.count_substrings("abc") == 3
    assert mod.count_substrings("aaa") == 6
    assert mod.count_substrings("abba") == 6
    assert mod.count_substrings("racecar") == 10
    assert mod.count_substrings("aa") == 3
    assert mod.count_substrings("ab") == 2
    # Edge cases: empty string, single character
    assert mod.count_substrings("") == 0
    assert mod.count_substrings("a") == 1


def test_surrounded_regions():
    mod = load("graphs/surrounded_regions.py")
    board = [
        ["X", "X", "X", "X"],
        ["X", "O", "O", "X"],
        ["X", "X", "O", "X"],
        ["X", "O", "X", "X"],
    ]
    assert mod.solve(board) == [
        ["X", "X", "X", "X"],
        ["X", "X", "X", "X"],
        ["X", "X", "X", "X"],
        ["X", "O", "X", "X"],
    ]
    # Input must not be mutated
    assert board[1][1] == "O"
    # Border regions survive entirely
    assert mod.solve([["O", "O"], ["O", "O"]]) == [["O", "O"], ["O", "O"]]
    assert mod.solve([["X", "O", "X"], ["X", "O", "X"], ["X", "X", "X"]]) == [
        ["X", "O", "X"],
        ["X", "O", "X"],
        ["X", "X", "X"],
    ]
    # Edge cases: empty board, single cell
    assert mod.solve([]) == []
    assert mod.solve([[]]) == [[]]
    assert mod.solve([["O"]]) == [["O"]]
    assert mod.solve([["X"]]) == [["X"]]


def test_evaluate_reverse_polish_notation():
    mod = load("stack/evaluate_reverse_polish_notation.py")
    assert mod.eval_rpn(["2", "1", "+", "3", "*"]) == 9
    assert mod.eval_rpn(["4", "13", "5", "/", "+"]) == 6
    assert mod.eval_rpn(["10", "6", "9", "3", "+", "-11", "*", "/", "*", "17", "+", "5", "+"]) == 22
    # Division truncates toward zero, in both signs
    assert mod.eval_rpn(["7", "2", "/"]) == 3
    assert mod.eval_rpn(["-7", "2", "/"]) == -3
    assert mod.eval_rpn(["7", "-2", "/"]) == -3
    # Operand order for subtraction and division
    assert mod.eval_rpn(["3", "5", "-"]) == -2
    assert mod.eval_rpn(["2", "6", "/"]) == 0
    # Edge cases: single value, single negative value, malformed input
    assert mod.eval_rpn(["42"]) == 42
    assert mod.eval_rpn(["-11"]) == -11
    import pytest

    for bad in ([], ["1", "+"], ["1", "2"], ["1", "x", "+"]):
        with pytest.raises(ValueError):
            mod.eval_rpn(bad)


def test_meeting_rooms_ii():
    mod = load("intervals/meeting_rooms_ii.py")
    assert mod.min_meeting_rooms([[0, 30], [5, 10], [15, 20]]) == 2
    assert mod.min_meeting_rooms([[7, 10], [2, 4]]) == 1
    # Touching endpoints can share a room
    assert mod.min_meeting_rooms([[0, 5], [5, 10], [10, 15]]) == 1
    # Fully nested meetings each need their own room
    assert mod.min_meeting_rooms([[1, 10], [2, 9], [3, 8]]) == 3
    assert mod.min_meeting_rooms([[15, 20], [0, 10], [5, 12], [11, 16]]) == 2
    assert mod.min_meeting_rooms([[1, 5], [1, 5], [1, 5]]) == 3
    # Edge cases: empty input, single meeting
    assert mod.min_meeting_rooms([]) == 0
    assert mod.min_meeting_rooms([[1, 4]]) == 1
    # Input must not be mutated
    data = [[7, 10], [2, 4]]
    mod.min_meeting_rooms(data)
    assert data == [[7, 10], [2, 4]]


def test_binary_tree_zigzag_level_order_traversal():
    mod = load("trees/binary_tree_zigzag_level_order_traversal.py")
    tree = mod.TreeNode(3, mod.TreeNode(9), mod.TreeNode(20, mod.TreeNode(15), mod.TreeNode(7)))
    assert mod.zigzag_level_order(tree) == [[3], [20, 9], [15, 7]]
    deep = mod.TreeNode(
        1,
        mod.TreeNode(2, mod.TreeNode(4), mod.TreeNode(5)),
        mod.TreeNode(3, mod.TreeNode(6), mod.TreeNode(7)),
    )
    assert mod.zigzag_level_order(deep) == [[1], [3, 2], [4, 5, 6, 7]]
    # A left-only chain reads one value per level, direction irrelevant
    chain = mod.TreeNode(1, mod.TreeNode(2, mod.TreeNode(3)))
    assert mod.zigzag_level_order(chain) == [[1], [2], [3]]
    # Edge cases: empty tree, single node
    assert mod.zigzag_level_order(None) == []
    assert mod.zigzag_level_order(mod.TreeNode(42)) == [[42]]


def test_word_dictionary():
    mod = load("tries/word_dictionary.py")
    dictionary = mod.WordDictionary()
    dictionary.add_word("bad")
    dictionary.add_word("dad")
    dictionary.add_word("mad")
    assert dictionary.search("pad") is False
    assert dictionary.search(".ad") is True
    assert dictionary.search("b..") is True
    assert dictionary.search("bad") is True
    # Length must match exactly: prefixes and extensions do not match
    assert dictionary.search("ba") is False
    assert dictionary.search("b.") is False
    assert dictionary.search("....") is False
    # A pattern of only dots matches any stored word of that length
    assert dictionary.search("...") is True
    # Edge cases: empty dictionary, empty pattern, re-adding a word
    empty = mod.WordDictionary()
    assert empty.search("a") is False
    assert empty.search(".") is False
    assert empty.search("") is False
    dictionary.add_word("bad")
    assert dictionary.search("bad") is True


def test_jump_game():
    mod = load("dynamic_programming/jump_game.py")
    assert mod.can_jump([2, 3, 1, 1, 4]) is True
    assert mod.can_jump([3, 2, 1, 0, 4]) is False
    # A zero in the middle is fine when a longer jump clears it
    assert mod.can_jump([2, 0, 0]) is True
    assert mod.can_jump([1, 0, 1]) is False
    # Exact-length final jump and an overshooting jump both reach
    assert mod.can_jump([1, 1, 1, 1]) is True
    assert mod.can_jump([5, 0, 0, 0, 0]) is True
    # Edge cases: empty input, single element (already at the end)
    assert mod.can_jump([]) is False
    assert mod.can_jump([0]) is True
    assert mod.can_jump([2]) is True


def test_letter_combinations_of_a_phone_number():
    mod = load("backtracking/letter_combinations_of_a_phone_number.py")
    assert mod.letter_combinations("23") == [
        "ad", "ae", "af", "bd", "be", "bf", "cd", "ce", "cf",
    ]
    assert mod.letter_combinations("2") == ["a", "b", "c"]
    # Four-letter keys: 7 and 9 each produce four combinations alone
    assert mod.letter_combinations("7") == ["p", "q", "r", "s"]
    assert mod.letter_combinations("79") == [
        "pw", "px", "py", "pz", "qw", "qx", "qy", "qz",
        "rw", "rx", "ry", "rz", "sw", "sx", "sy", "sz",
    ]
    assert len(mod.letter_combinations("234")) == 27
    # Edge cases: empty input, invalid digits raise
    assert mod.letter_combinations("") == []
    import pytest

    for bad in ("1", "0", "2a"):
        with pytest.raises(ValueError):
            mod.letter_combinations(bad)


def test_construct_binary_tree_from_preorder_and_inorder():
    mod = load("trees/construct_binary_tree_from_preorder_and_inorder.py")
    tree = mod.build_tree([3, 9, 20, 15, 7], [9, 3, 15, 20, 7])
    assert mod.level_order(tree) == [3, 9, 20, None, None, 15, 7]
    # Left and right chains
    assert mod.level_order(mod.build_tree([1, 2, 3], [3, 2, 1])) == [1, 2, None, 3]
    assert mod.level_order(mod.build_tree([1, 2, 3], [1, 2, 3])) == [1, None, 2, None, 3]
    # A balanced tree round-trips through both traversals
    balanced = mod.build_tree([1, 2, 4, 5, 3, 6, 7], [4, 2, 5, 1, 6, 3, 7])
    assert mod.level_order(balanced) == [1, 2, 3, 4, 5, 6, 7]
    # Edge cases: empty traversals, single node
    assert mod.build_tree([], []) is None
    single = mod.build_tree([42], [42])
    assert single is not None and single.val == 42
    assert single.left is None and single.right is None
    # Inconsistent inputs raise: length, value set, duplicates, structure
    import pytest

    for bad_pre, bad_in in (
        ([1, 2], [1]),
        ([1, 2], [1, 3]),
        ([1, 1], [1, 1]),
        ([2, 1, 3], [3, 2, 1]),
    ):
        with pytest.raises(ValueError):
            mod.build_tree(bad_pre, bad_in)
    # Inputs must not be mutated
    pre, ino = [3, 9, 20, 15, 7], [9, 3, 15, 20, 7]
    mod.build_tree(pre, ino)
    assert pre == [3, 9, 20, 15, 7] and ino == [9, 3, 15, 20, 7]


def test_find_peak_element():
    mod = load("binary_search/find_peak_element.py")
    assert mod.find_peak_element([1, 2, 3, 1]) == 2
    assert mod.find_peak_element([1, 2, 1, 3, 5, 6, 4]) == 5
    # Monotone lists peak at an endpoint
    assert mod.find_peak_element([1, 2, 3, 4]) == 3
    assert mod.find_peak_element([4, 3, 2, 1]) == 0
    assert mod.find_peak_element([2, 1]) == 0
    assert mod.find_peak_element([1, 2]) == 1
    # Every returned index is a genuine peak on multi-peak inputs
    for nums in ([1, 3, 2, 4, 1, 5], [5, 1, 4, 2, 3], [1, 5, 2, 6, 3, 7, 4]):
        idx = mod.find_peak_element(nums)
        assert idx is not None
        left = nums[idx - 1] if idx > 0 else float("-inf")
        right = nums[idx + 1] if idx < len(nums) - 1 else float("-inf")
        assert nums[idx] > left and nums[idx] > right
    # Edge cases: empty input, single element
    assert mod.find_peak_element([]) is None
    assert mod.find_peak_element([42]) == 0


def test_k_closest_points_to_origin():
    mod = load("heap/k_closest_points_to_origin.py")
    def as_set(result):
        return {tuple(p) for p in result}
    assert as_set(mod.k_closest([[1, 3], [-2, 2]], 1)) == {(-2, 2)}
    assert as_set(mod.k_closest([[3, 3], [5, -1], [-2, 4]], 2)) == {(3, 3), (-2, 4)}
    assert as_set(mod.k_closest([[0, 0], [1, 1], [2, 2]], 2)) == {(0, 0), (1, 1)}
    # Ties: any equally-close point is acceptable, count must be k
    tied = mod.k_closest([[1, 0], [0, 1], [-1, 0], [0, -1]], 2)
    assert len(tied) == 2 and all(p[0] * p[0] + p[1] * p[1] == 1 for p in tied)
    # Edge cases: empty input, single point, non-positive k, k beyond n
    assert mod.k_closest([], 3) == []
    assert mod.k_closest([[5, 5]], 1) == [[5, 5]]
    assert mod.k_closest([[1, 1], [2, 2]], 0) == []
    assert as_set(mod.k_closest([[2, 2], [1, 1]], 5)) == {(1, 1), (2, 2)}


def test_permutation_in_string():
    mod = load("sliding_window/permutation_in_string.py")
    assert mod.check_inclusion("ab", "eidbaooo") is True
    assert mod.check_inclusion("ab", "eidboaoo") is False
    assert mod.check_inclusion("adc", "dcda") is True
    assert mod.check_inclusion("hello", "ooolleoooleh") is False
    assert mod.check_inclusion("ab", "ab") is True
    # Repeated characters must match counts, not just membership
    assert mod.check_inclusion("aab", "baa") is True
    assert mod.check_inclusion("aab", "bab") is False
    # Edge cases: empty pattern, single character, pattern longer than text
    assert mod.check_inclusion("", "abc") is True
    assert mod.check_inclusion("a", "a") is True
    assert mod.check_inclusion("a", "b") is False
    assert mod.check_inclusion("abc", "ab") is False
    assert mod.check_inclusion("abc", "") is False


def test_subtree_of_another_tree():
    mod = load("trees/subtree_of_another_tree.py")
    root = mod.TreeNode(
        3,
        mod.TreeNode(4, mod.TreeNode(1), mod.TreeNode(2)),
        mod.TreeNode(5),
    )
    sub = mod.TreeNode(4, mod.TreeNode(1), mod.TreeNode(2))
    assert mod.is_subtree(root, sub) is True
    # Same values but root's 2 carries an extra left child 0: not a match
    root_extra = mod.TreeNode(
        3,
        mod.TreeNode(4, mod.TreeNode(1), mod.TreeNode(2, mod.TreeNode(0))),
        mod.TreeNode(5),
    )
    assert mod.is_subtree(root_extra, sub) is False
    # A tree is a subtree of itself; match can sit deep on either side
    assert mod.is_subtree(root, root) is True
    deep = mod.TreeNode(1, mod.TreeNode(2), mod.TreeNode(3, mod.TreeNode(4, mod.TreeNode(5))))
    assert mod.is_subtree(deep, mod.TreeNode(4, mod.TreeNode(5))) is True
    assert mod.is_subtree(deep, mod.TreeNode(4, None, mod.TreeNode(5))) is False
    # Repeated values: structure, not value presence, decides
    ones = mod.TreeNode(1, mod.TreeNode(1), mod.TreeNode(1))
    assert mod.is_subtree(ones, mod.TreeNode(1)) is True
    # No node in `ones` has exactly one child, so a one-child sub never matches
    assert mod.is_subtree(ones, mod.TreeNode(1, mod.TreeNode(1))) is False
    # The identical full tree matches; a deeper left spine does not
    assert mod.is_subtree(ones, mod.TreeNode(1, mod.TreeNode(1), mod.TreeNode(1))) is True
    assert mod.is_subtree(ones, mod.TreeNode(1, mod.TreeNode(1, mod.TreeNode(1)), mod.TreeNode(1))) is False
    # Edge cases: empty trees, single nodes
    assert mod.is_subtree(None, None) is True
    assert mod.is_subtree(mod.TreeNode(1), None) is True
    assert mod.is_subtree(None, mod.TreeNode(1)) is False
    assert mod.is_subtree(mod.TreeNode(1), mod.TreeNode(1)) is True
    assert mod.is_subtree(mod.TreeNode(1), mod.TreeNode(2)) is False


def test_target_sum():
    mod = load("dynamic_programming/target_sum.py")
    assert mod.find_target_sum_ways([1, 1, 1, 1, 1], 3) == 5
    assert mod.find_target_sum_ways([1], 1) == 1
    assert mod.find_target_sum_ways([1, 2, 3], 0) == 2
    assert mod.find_target_sum_ways([1, 2, 3, 4, 5], 5) == 3
    # Zeros multiply the count: each 0 takes either sign freely
    assert mod.find_target_sum_ways([0, 0, 1], 1) == 4
    assert mod.find_target_sum_ways([0], 0) == 2
    # Negative targets are symmetric to positive ones
    assert mod.find_target_sum_ways([1, 1, 1, 1, 1], -3) == 5
    assert mod.find_target_sum_ways([2], -2) == 1
    # No-solution cases: unreachable magnitude and wrong parity
    assert mod.find_target_sum_ways([1, 2], 10) == 0
    assert mod.find_target_sum_ways([1, 2], 2) == 0
    assert mod.find_target_sum_ways([1], 0) == 0
    # Edge cases: empty input, single element
    assert mod.find_target_sum_ways([], 0) == 1
    assert mod.find_target_sum_ways([], 5) == 0
    assert mod.find_target_sum_ways([7], 7) == 1


def test_house_robber_ii():
    mod = load("dynamic_programming/house_robber_ii.py")
    assert mod.rob_circular([2, 3, 2]) == 3
    assert mod.rob_circular([1, 2, 3, 1]) == 4
    assert mod.rob_circular([1, 2, 3]) == 3
    assert mod.rob_circular([2, 7, 9, 3, 1]) == 11
    # Circle constraint bites: linear optimum 2+9+1 is not allowed here
    assert mod.rob_circular([1, 3, 1, 3, 100]) == 103
    # Edge cases: empty input, single house, two houses
    assert mod.rob_circular([]) == 0
    assert mod.rob_circular([5]) == 5
    assert mod.rob_circular([1, 2]) == 2
    assert mod.rob_circular([2, 1]) == 2


def test_gas_station():
    mod = load("arrays/gas_station.py")
    assert mod.can_complete_circuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]) == 3
    assert mod.can_complete_circuit([5, 1, 2, 3, 4], [4, 4, 1, 5, 1]) == 4
    assert mod.can_complete_circuit([3, 1, 1], [1, 2, 2]) == 0
    # No-solution cases: total gas below total cost
    assert mod.can_complete_circuit([2, 3, 4], [3, 4, 3]) == -1
    assert mod.can_complete_circuit([1, 1], [2, 2]) == -1
    # Edge cases: empty input, single station, mismatched lengths
    assert mod.can_complete_circuit([], []) == -1
    assert mod.can_complete_circuit([1], [1]) == 0
    assert mod.can_complete_circuit([1], [2]) == -1
    assert mod.can_complete_circuit([2], [1]) == 0
    assert mod.can_complete_circuit([1, 2], [1]) == -1


def test_reorder_list():
    mod = load("linked_list/reorder_list.py")
    def reordered(values):
        return mod.list_to_array(mod.reorder_list(mod.build_list(values)))
    assert reordered([1, 2, 3, 4]) == [1, 4, 2, 3]
    assert reordered([1, 2, 3, 4, 5]) == [1, 5, 2, 4, 3]
    assert reordered([1, 2, 3]) == [1, 3, 2]
    assert reordered([1, 2, 3, 4, 5, 6]) == [1, 6, 2, 5, 3, 4]
    # The head node object is unchanged: the reorder is purely rewiring
    head = mod.build_list([1, 2, 3, 4])
    assert mod.reorder_list(head) is head
    # Edge cases: empty list, single node, two nodes
    assert mod.reorder_list(None) is None
    assert reordered([]) == []
    assert reordered([1]) == [1]
    assert reordered([1, 2]) == [1, 2]


def test_accounts_merge():
    mod = load("graphs/accounts_merge.py")
    assert mod.accounts_merge([
        ["John", "johnsmith@mail.com", "john_newyork@mail.com"],
        ["John", "johnsmith@mail.com", "john00@mail.com"],
        ["Mary", "mary@mail.com"],
        ["John", "johnnybravo@mail.com"],
    ]) == [
        ["John", "john00@mail.com", "john_newyork@mail.com", "johnsmith@mail.com"],
        ["John", "johnnybravo@mail.com"],
        ["Mary", "mary@mail.com"],
    ]
    # Transitive merge: accounts 1-2 share b@, 2-3 share c@, so all three merge
    assert mod.accounts_merge([
        ["Alex", "a@mail.com", "b@mail.com"],
        ["Alex", "b@mail.com", "c@mail.com"],
        ["Alex", "c@mail.com", "d@mail.com"],
    ]) == [["Alex", "a@mail.com", "b@mail.com", "c@mail.com", "d@mail.com"]]
    # Same name but no shared email: accounts stay separate
    assert mod.accounts_merge([
        ["Alex", "a@mail.com"],
        ["Alex", "z@mail.com"],
    ]) == [["Alex", "a@mail.com"], ["Alex", "z@mail.com"]]
    # Duplicate emails inside one account collapse to a single entry
    assert mod.accounts_merge([
        ["Alex", "a@mail.com", "a@mail.com"],
    ]) == [["Alex", "a@mail.com"]]
    # Edge cases: no accounts, single account, account with no emails
    assert mod.accounts_merge([]) == []
    assert mod.accounts_merge([["Alex", "alex@mail.com"]]) == [["Alex", "alex@mail.com"]]
    assert mod.accounts_merge([["Alex"]]) == [["Alex"]]


def test_combination_sum_ii():
    mod = load("backtracking/combination_sum_ii.py")
    assert mod.combination_sum2([10, 1, 2, 7, 6, 1, 5], 8) == [
        [1, 1, 6],
        [1, 2, 5],
        [1, 7],
        [2, 6],
    ]
    assert mod.combination_sum2([2, 5, 2, 1, 2], 5) == [[1, 2, 2], [5]]
    # Each candidate is used at most once, unlike Combination Sum I
    assert mod.combination_sum2([2, 3], 6) == []
    assert mod.combination_sum2([3], 6) == []
    # Duplicates in the input never produce duplicate combinations
    assert mod.combination_sum2([1, 1, 1], 2) == [[1, 1]]
    assert mod.combination_sum2([1, 1, 1], 3) == [[1, 1, 1]]
    assert mod.combination_sum2([1, 1, 1], 1) == [[1]]
    # No-solution and edge cases: empty input, single element, zero target
    assert mod.combination_sum2([2], 1) == []
    assert mod.combination_sum2([5], 5) == [[5]]
    assert mod.combination_sum2([], 5) == []
    assert mod.combination_sum2([2, 3], 0) == [[]]


def test_copy_list_with_random_pointer():
    mod = load("linked_list/copy_list_with_random_pointer.py")
    spec = [(7, None), (13, 0), (11, 4), (10, 2), (1, 0)]
    original = mod.build_list(spec)
    copied = mod.copy_random_list(original)
    assert mod.list_to_pairs(copied) == spec
    # A deep copy shares no node objects with the original
    original_nodes = mod.collect_nodes(original)
    copied_nodes = mod.collect_nodes(copied)
    assert len(copied_nodes) == len(original_nodes)
    assert all(c is not o for c, o in zip(copied_nodes, original_nodes))
    # Mutating the copy leaves the original untouched
    copied.val = 99
    assert mod.list_to_pairs(original) == spec
    # Self-random, backward-random and all-None random wiring
    assert mod.list_to_pairs(mod.copy_random_list(mod.build_list([(1, 0)]))) == [(1, 0)]
    assert mod.list_to_pairs(
        mod.copy_random_list(mod.build_list([(1, 1), (2, 0)]))
    ) == [(1, 1), (2, 0)]
    assert mod.list_to_pairs(
        mod.copy_random_list(mod.build_list([(1, None), (2, None)]))
    ) == [(1, None), (2, None)]
    # Edge cases: empty list, single node
    assert mod.copy_random_list(None) is None
    assert mod.list_to_pairs(mod.copy_random_list(mod.build_list([(5, None)]))) == [
        (5, None)
    ]


def test_number_of_provinces():
    mod = load("graphs/number_of_provinces.py")
    assert mod.find_circle_num([[1, 1, 0], [1, 1, 0], [0, 0, 1]]) == 2
    assert mod.find_circle_num([[1, 0, 0], [0, 1, 0], [0, 0, 1]]) == 3
    assert mod.find_circle_num([[1, 1, 1], [1, 1, 1], [1, 1, 1]]) == 1
    # Transitive connection merges all three cities into one province
    assert mod.find_circle_num([[1, 1, 0], [1, 1, 1], [0, 1, 1]]) == 1
    assert mod.find_circle_num([
        [1, 0, 0, 1],
        [0, 1, 1, 0],
        [0, 1, 1, 0],
        [1, 0, 0, 1],
    ]) == 2
    # Edge cases: empty input, single city, non-square matrix
    assert mod.find_circle_num([]) == 0
    assert mod.find_circle_num([[1]]) == 1
    assert mod.find_circle_num([[0]]) == 1
    assert mod.find_circle_num([[1, 1], [1]]) == 0


def test_maximum_product_subarray():
    mod = load("dynamic_programming/maximum_product_subarray.py")
    assert mod.max_product([2, 3, -2, 4]) == 6
    assert mod.max_product([-2, 0, -1]) == 0
    # Two negatives make the whole-array product the maximum
    assert mod.max_product([-2, 3, -4]) == 24
    assert mod.max_product([2, -5, -2, -4, 3]) == 24
    # A zero splits the array; the best run is on one side of it
    assert mod.max_product([-3, 0, 4, 5]) == 20
    assert mod.max_product([0, -3, -4]) == 12
    # Edge cases: empty input, single element, all zeros, all negatives
    assert mod.max_product([]) == 0
    assert mod.max_product([5]) == 5
    assert mod.max_product([-5]) == -5
    assert mod.max_product([0, 0, 0]) == 0
    assert mod.max_product([-2, -3]) == 6


def test_jump_game_ii():
    mod = load("dynamic_programming/jump_game_ii.py")
    assert mod.jump([2, 3, 1, 1, 4]) == 2
    assert mod.jump([2, 3, 0, 1, 4]) == 2
    assert mod.jump([1, 1, 1, 1]) == 3
    assert mod.jump([5, 0, 0, 0, 0]) == 1
    # Unreachable ends return -1 rather than looping or over-counting
    assert mod.jump([3, 2, 1, 0, 4]) == -1
    assert mod.jump([0, 1]) == -1
    # Edge cases: empty input, single element
    assert mod.jump([]) == -1
    assert mod.jump([0]) == 0
    assert mod.jump([7]) == 0


def test_asteroid_collision():
    mod = load("stack/asteroid_collision.py")
    assert mod.asteroid_collision([5, 10, -5]) == [5, 10]
    assert mod.asteroid_collision([8, -8]) == []
    assert mod.asteroid_collision([10, 2, -5]) == [10]
    assert mod.asteroid_collision([1, 2, 3, -3]) == [1, 2]
    # Moving apart or in the same direction: nothing collides
    assert mod.asteroid_collision([-2, -1, 1, 2]) == [-2, -1, 1, 2]
    assert mod.asteroid_collision([1, 2, 3]) == [1, 2, 3]
    assert mod.asteroid_collision([-3, -2, -1]) == [-3, -2, -1]
    # Edge cases: empty input, single asteroid
    assert mod.asteroid_collision([]) == []
    assert mod.asteroid_collision([5]) == [5]
    assert mod.asteroid_collision([-5]) == [-5]


def test_balanced_binary_tree():
    mod = load("trees/balanced_binary_tree.py")
    balanced = mod.TreeNode(3, mod.TreeNode(9), mod.TreeNode(20, mod.TreeNode(15), mod.TreeNode(7)))
    assert mod.is_balanced(balanced) is True
    unbalanced = mod.TreeNode(
        1,
        mod.TreeNode(2, mod.TreeNode(3, mod.TreeNode(4), mod.TreeNode(4)), mod.TreeNode(3)),
        mod.TreeNode(2),
    )
    assert mod.is_balanced(unbalanced) is False
    # Imbalance deep in a subtree is caught even when the root looks fine
    deep = mod.TreeNode(1, mod.TreeNode(2, mod.TreeNode(3, mod.TreeNode(4))), mod.TreeNode(2))
    assert mod.is_balanced(deep) is False
    perfect = mod.TreeNode(1, mod.TreeNode(2, mod.TreeNode(4), mod.TreeNode(5)), mod.TreeNode(3, mod.TreeNode(6), mod.TreeNode(7)))
    assert mod.is_balanced(perfect) is True
    # Edge cases: empty tree, single node, straight chain
    assert mod.is_balanced(None) is True
    assert mod.is_balanced(mod.TreeNode(1)) is True
    assert mod.is_balanced(mod.TreeNode(1, mod.TreeNode(2, mod.TreeNode(3)))) is False


def test_kth_largest_element_in_a_stream():
    mod = load("design/kth_largest_element_in_a_stream.py")
    stream = mod.KthLargest(3, [4, 5, 8, 2])
    assert stream.add(3) == 4
    assert stream.add(5) == 5
    assert stream.add(10) == 5
    assert stream.add(9) == 8
    assert stream.add(4) == 8
    # k = 1 is the running maximum; duplicates count individually
    top = mod.KthLargest(1, [7])
    assert top.add(3) == 7
    assert top.add(9) == 9
    dup = mod.KthLargest(2, [5, 5])
    assert dup.add(5) == 5
    assert dup.add(1) == 5
    # Edge cases: empty initial stream, single element, negatives, bad k
    empty = mod.KthLargest(2, [])
    assert empty.add(-5) == -5
    assert empty.add(-1) == -5
    assert empty.add(0) == -1
    assert mod.KthLargest(1, []).add(42) == 42
    import pytest

    with pytest.raises(ValueError):
        mod.KthLargest(0, [1, 2])


def test_remove_nth_node_from_end():
    mod = load("linked_list/remove_nth_node_from_end.py")
    assert mod.list_to_array(mod.remove_nth_from_end(mod.build_list([1, 2, 3, 4, 5]), 2)) == [1, 2, 3, 5]
    assert mod.list_to_array(mod.remove_nth_from_end(mod.build_list([1, 2, 3, 4, 5]), 5)) == [2, 3, 4, 5]
    assert mod.list_to_array(mod.remove_nth_from_end(mod.build_list([1, 2]), 1)) == [1]
    # Edge cases: single node removed, empty/invalid n raises
    assert mod.list_to_array(mod.remove_nth_from_end(mod.build_list([1]), 1)) == []
    import pytest

    with pytest.raises(ValueError):
        mod.remove_nth_from_end(None, 1)
    with pytest.raises(ValueError):
        mod.remove_nth_from_end(mod.build_list([1, 2]), 3)
    with pytest.raises(ValueError):
        mod.remove_nth_from_end(mod.build_list([1, 2]), 0)


def test_interleaving_string():
    mod = load("advanced_dp/interleaving_string.py")
    assert mod.is_interleave("aabcc", "dbbca", "aadbbcbcac") is True
    assert mod.is_interleave("aabcc", "dbbca", "aadbbbaccc") is False
    assert mod.is_interleave("abc", "def", "adbcef") is True
    assert mod.is_interleave("abc", "def", "abdecf") is True
    # Order inside a source cannot be reversed by interleaving
    assert mod.is_interleave("ab", "cd", "acbd") is True
    assert mod.is_interleave("ab", "cd", "bacd") is False
    # Edge cases: empty strings, one empty source, length mismatch
    assert mod.is_interleave("", "", "") is True
    assert mod.is_interleave("", "b", "b") is True
    assert mod.is_interleave("a", "", "a") is True
    assert mod.is_interleave("a", "", "b") is False
    assert mod.is_interleave("a", "b", "abc") is False
    assert mod.is_interleave("", "", "a") is False


def test_matrix_01():
    mod = load("graphs/matrix_01.py")
    assert mod.update_matrix([[0, 0, 0], [0, 1, 0], [1, 1, 1]]) == [[0, 0, 0], [0, 1, 0], [1, 2, 1]]
    assert mod.update_matrix([[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == [[0, 0, 0], [0, 1, 0], [0, 0, 0]]
    assert mod.update_matrix([[0, 1], [1, 1]]) == [[0, 1], [1, 2]]
    # The input matrix is never mutated
    src = [[0, 1], [1, 1]]
    mod.update_matrix(src)
    assert src == [[0, 1], [1, 1]]
    # Edge cases: empty input, single cell, no zero anywhere (unreachable)
    assert mod.update_matrix([]) == []
    assert mod.update_matrix([[0]]) == [[0]]
    assert mod.update_matrix([[1]]) == [[-1]]
    assert mod.update_matrix([[1, 1], [1, 1]]) == [[-1, -1], [-1, -1]]


def test_partition_labels():
    mod = load("strings/partition_labels.py")
    assert mod.partition_labels("ababcbacadefegdehijhklij") == [9, 7, 8]
    assert mod.partition_labels("eccbbbbdec") == [10]
    # All-distinct letters split fully; one repeated letter never splits
    assert mod.partition_labels("abc") == [1, 1, 1]
    assert mod.partition_labels("aaaa") == [4]
    assert mod.partition_labels("abac") == [3, 1]
    # Sizes always sum back to the string length
    assert sum(mod.partition_labels("qiejxqfnqceocmy")) == len("qiejxqfnqceocmy")
    # Edge cases: empty string, single character
    assert mod.partition_labels("") == []
    assert mod.partition_labels("a") == [1]


def test_find_all_anagrams_in_a_string():
    mod = load("sliding_window/find_all_anagrams_in_a_string.py")
    assert mod.find_anagrams("cbaebabacd", "abc") == [0, 6]
    assert mod.find_anagrams("abab", "ab") == [0, 1, 2]
    assert mod.find_anagrams("baa", "aa") == [1]
    assert mod.find_anagrams("abc", "def") == []
    # Repeated characters must match with multiplicity, not just presence
    assert mod.find_anagrams("aaba", "aa") == [0]
    assert mod.find_anagrams("aaaa", "aa") == [0, 1, 2]
    # Edge cases: empty strings, single character, pattern longer than text
    assert mod.find_anagrams("", "a") == []
    assert mod.find_anagrams("abc", "") == []
    assert mod.find_anagrams("", "") == []
    assert mod.find_anagrams("a", "a") == [0]
    assert mod.find_anagrams("a", "b") == []
    assert mod.find_anagrams("ab", "abc") == []


def test_longest_palindromic_subsequence():
    mod = load("dynamic_programming/longest_palindromic_subsequence.py")
    assert mod.longest_palindromic_subseq("bbbab") == 4
    assert mod.longest_palindromic_subseq("cbbd") == 2
    assert mod.longest_palindromic_subseq("abc") == 1
    assert mod.longest_palindromic_subseq("racecar") == 7
    assert mod.longest_palindromic_subseq("agbdba") == 5
    assert mod.longest_palindromic_subseq("character") == 5
    # Edge cases: empty string, single character, all same / no repeats
    assert mod.longest_palindromic_subseq("") == 0
    assert mod.longest_palindromic_subseq("a") == 1
    assert mod.longest_palindromic_subseq("aa") == 2
    assert mod.longest_palindromic_subseq("ab") == 1
    assert mod.longest_palindromic_subseq("aaaa") == 4


def test_last_stone_weight():
    mod = load("heap/last_stone_weight.py")
    assert mod.last_stone_weight([2, 7, 4, 1, 8, 1]) == 1
    assert mod.last_stone_weight([1]) == 1
    assert mod.last_stone_weight([2, 2]) == 0
    assert mod.last_stone_weight([9, 3, 2, 10]) == 0
    assert mod.last_stone_weight([31, 26, 33, 21, 40]) == 9
    # Edge cases: empty input, single stone, all equal stones
    assert mod.last_stone_weight([]) == 0
    assert mod.last_stone_weight([7]) == 7
    assert mod.last_stone_weight([5, 5, 5, 5]) == 0


def test_decode_string():
    mod = load("stack/decode_string.py")
    assert mod.decode_string("3[a]2[bc]") == "aaabcbc"
    assert mod.decode_string("3[a2[c]]") == "accaccacc"
    assert mod.decode_string("2[abc]3[cd]ef") == "abcabccdcdcdef"
    assert mod.decode_string("abc3[cd]xyz") == "abccdcdcdxyz"
    assert mod.decode_string("10[a]") == "a" * 10
    assert mod.decode_string("2[2[b]c]") == "bbcbbc"
    # Edge cases: empty input, no encoding, single character
    assert mod.decode_string("") == ""
    assert mod.decode_string("abc") == "abc"
    assert mod.decode_string("a") == "a"
    assert mod.decode_string("1[x]") == "x"


def test_search_a_2d_matrix_ii():
    mod = load("binary_search/search_a_2d_matrix_ii.py")
    grid = [[1, 4, 7, 11, 15], [2, 5, 8, 12, 19], [3, 6, 9, 16, 22], [10, 13, 14, 17, 24], [18, 21, 23, 26, 30]]
    assert mod.search_matrix_ii(grid, 5) is True
    assert mod.search_matrix_ii(grid, 20) is False
    assert mod.search_matrix_ii(grid, 1) is True
    assert mod.search_matrix_ii(grid, 30) is True
    assert mod.search_matrix_ii(grid, 0) is False
    assert mod.search_matrix_ii(grid, 31) is False
    # Edge cases: empty matrix, empty row, single cell, single row/column, no-solution
    assert mod.search_matrix_ii([], 1) is False
    assert mod.search_matrix_ii([[]], 1) is False
    assert mod.search_matrix_ii([[1]], 1) is True
    assert mod.search_matrix_ii([[1]], 2) is False
    assert mod.search_matrix_ii([[1, 3, 5]], 3) is True
    assert mod.search_matrix_ii([[1], [3], [5]], 4) is False


def test_car_fleet():
    mod = load("stack/car_fleet.py")
    assert mod.car_fleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]) == 3
    assert mod.car_fleet(10, [3], [3]) == 1
    assert mod.car_fleet(100, [0, 2, 4], [4, 2, 1]) == 1
    assert mod.car_fleet(10, [0, 5], [1, 1]) == 2
    assert mod.car_fleet(10, [0, 5], [2, 1]) == 1
    # Edge cases: no cars, single car, identical cars
    assert mod.car_fleet(12, [], []) == 0
    assert mod.car_fleet(12, [11], [1]) == 1
    assert mod.car_fleet(12, [0, 0], [1, 1]) == 1
    assert mod.car_fleet(12, [0, 6], [1, 2]) == 2


def test_graph_valid_tree():
    mod = load("graphs/graph_valid_tree.py")
    assert mod.valid_tree(5, [[0, 1], [0, 2], [0, 3], [1, 4]]) is True
    assert mod.valid_tree(5, [[0, 1], [1, 2], [2, 3], [1, 3], [1, 4]]) is False
    assert mod.valid_tree(5, [[0, 1], [1, 2], [2, 0], [3, 4]]) is False
    assert mod.valid_tree(4, [[0, 1], [2, 3], [1, 2]]) is True
    # Edge cases: single node, empty graph, wrong edge counts, self-loop, no-solution
    assert mod.valid_tree(1, []) is True
    assert mod.valid_tree(0, []) is False
    assert mod.valid_tree(2, [[0, 1]]) is True
    assert mod.valid_tree(2, []) is False
    assert mod.valid_tree(3, [[0, 1], [1, 2], [0, 2]]) is False
    assert mod.valid_tree(2, [[0, 0]]) is False
    assert mod.valid_tree(3, [[0, 1], [1, 5]]) is False


def test_count_good_nodes_in_binary_tree():
    mod = load("trees/count_good_nodes_in_binary_tree.py")
    tree = mod.TreeNode(3, mod.TreeNode(1, mod.TreeNode(3)), mod.TreeNode(4, mod.TreeNode(1), mod.TreeNode(5)))
    assert mod.good_nodes(tree) == 4
    tree2 = mod.TreeNode(3, mod.TreeNode(3, mod.TreeNode(4), mod.TreeNode(2)))
    assert mod.good_nodes(tree2) == 3
    assert mod.good_nodes(mod.build_tree([3, 1, 4, 3, None, 1, 5])) == 4
    # Strictly decreasing path: only the root is good; equal values are good
    assert mod.good_nodes(mod.TreeNode(5, mod.TreeNode(4, mod.TreeNode(3)))) == 1
    assert mod.good_nodes(mod.TreeNode(2, mod.TreeNode(2), mod.TreeNode(2))) == 3
    assert mod.good_nodes(mod.TreeNode(-1, mod.TreeNode(-2), mod.TreeNode(0))) == 2
    # Edge cases: empty tree, single node
    assert mod.good_nodes(None) == 0
    assert mod.good_nodes(mod.TreeNode(1)) == 1
    assert mod.good_nodes(mod.build_tree([])) == 0


def test_palindrome_partitioning():
    mod = load("backtracking/palindrome_partitioning.py")
    assert mod.partition("aab") == [["a", "a", "b"], ["aa", "b"]]
    assert mod.partition("a") == [["a"]]
    assert mod.partition("abba") == [["a", "b", "b", "a"], ["a", "bb", "a"], ["abba"]]
    assert mod.partition("aaa") == [["a", "a", "a"], ["a", "aa"], ["aa", "a"], ["aaa"]]
    assert mod.partition("racecar") == [
        ["r", "a", "c", "e", "c", "a", "r"],
        ["r", "a", "cec", "a", "r"],
        ["r", "aceca", "r"],
        ["racecar"],
    ]
    # No multi-character palindrome: only the all-singletons partition
    assert mod.partition("abc") == [["a", "b", "c"]]
    # Edge cases: empty string, single character, repeated characters
    assert mod.partition("") == [[]]
    assert mod.partition("x") == [["x"]]
    assert len(mod.partition("aaaa")) == 8


def test_median_of_two_sorted_arrays():
    mod = load("binary_search/median_of_two_sorted_arrays.py")
    assert mod.find_median_sorted_arrays([1, 3], [2]) == 2.0
    assert mod.find_median_sorted_arrays([1, 2], [3, 4]) == 2.5
    assert mod.find_median_sorted_arrays([1, 2, 3, 4, 5], [6, 7, 8, 9, 10]) == 5.5
    assert mod.find_median_sorted_arrays([1, 3, 5], [2, 4, 6]) == 3.5
    assert mod.find_median_sorted_arrays([-5, -1], [0, 10]) == -0.5
    assert mod.find_median_sorted_arrays([1, 1, 1], [1, 1]) == 1.0
    assert mod.find_median_sorted_arrays([0, 0], [0, 0]) == 0.0
    # Longer array second: search must run over the shorter one either way
    assert mod.find_median_sorted_arrays([2], [1, 3, 4, 5]) == 3.0
    # Edge cases: empty side, single elements, no-solution (both empty)
    assert mod.find_median_sorted_arrays([], [1]) == 1.0
    assert mod.find_median_sorted_arrays([2], []) == 2.0
    assert mod.find_median_sorted_arrays([], [2, 3]) == 2.5
    assert mod.find_median_sorted_arrays([7], [7]) == 7.0
    try:
        mod.find_median_sorted_arrays([], [])
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for two empty arrays")


def test_minimum_height_trees():
    mod = load("graphs/minimum_height_trees.py")
    assert mod.find_min_height_trees(4, [[1, 0], [1, 2], [1, 3]]) == [1]
    assert mod.find_min_height_trees(6, [[3, 0], [3, 1], [3, 2], [3, 4], [5, 4]]) == [3, 4]
    assert mod.find_min_height_trees(5, [[0, 1], [1, 2], [2, 3], [3, 4]]) == [2]
    assert mod.find_min_height_trees(4, [[0, 1], [1, 2], [2, 3]]) == [1, 2]
    assert mod.find_min_height_trees(2, [[0, 1]]) == [0, 1]
    # Edge cases: empty tree, single node
    assert mod.find_min_height_trees(0, []) == []
    assert mod.find_min_height_trees(1, []) == [0]
    # No-solution inputs: not a tree
    for bad_n, bad_edges in [
        (3, [[0, 1]]),
        (3, [[0, 1], [1, 2], [2, 0]]),
        (4, [[0, 1], [1, 2], [2, 0]]),
        (2, [[0, 2]]),
        (2, [[0, 0]]),
    ]:
        try:
            mod.find_min_height_trees(bad_n, bad_edges)
        except ValueError:
            pass
        else:
            raise AssertionError(f"expected ValueError for {bad_n}, {bad_edges}")


def test_kth_smallest_element_in_a_sorted_matrix():
    mod = load("heap/kth_smallest_element_in_a_sorted_matrix.py")
    matrix = [[1, 5, 9], [10, 11, 13], [12, 13, 15]]
    assert mod.kth_smallest(matrix, 8) == 13
    assert mod.kth_smallest(matrix, 1) == 1
    assert mod.kth_smallest(matrix, 9) == 15
    assert mod.kth_smallest([[-5]], 1) == -5
    # Duplicates count with multiplicity; negatives; single row/column
    assert mod.kth_smallest([[1, 2], [1, 3]], 2) == 1
    assert mod.kth_smallest([[1, 2], [1, 3]], 3) == 2
    assert mod.kth_smallest([[-10, -3, 0], [-5, 2, 4], [-1, 3, 9]], 5) == 0
    assert mod.kth_smallest([[2, 4, 6, 8]], 3) == 6
    assert mod.kth_smallest([[2], [4], [6]], 2) == 4
    # Every rank matches the fully sorted order; input not mutated
    flat = sorted(value for row in matrix for value in row)
    for rank, expected in enumerate(flat, start=1):
        assert mod.kth_smallest(matrix, rank) == expected
    assert matrix == [[1, 5, 9], [10, 11, 13], [12, 13, 15]]
    # Edge cases: empty matrix, empty row, k out of range (no-solution)
    for bad_matrix, bad_k in [([], 1), ([[]], 1), (matrix, 0), (matrix, 10)]:
        try:
            mod.kth_smallest(bad_matrix, bad_k)
        except ValueError:
            pass
        else:
            raise AssertionError(f"expected ValueError for {bad_matrix}, k={bad_k}")


def test_sort_colors():
    mod = load("two_pointers/sort_colors.py")
    assert mod.sort_colors([2, 0, 2, 1, 1, 0]) == [0, 0, 1, 1, 2, 2]
    assert mod.sort_colors([2, 0, 1]) == [0, 1, 2]
    assert mod.sort_colors([1, 1, 1]) == [1, 1, 1]
    assert mod.sort_colors([2, 2, 0, 0]) == [0, 0, 2, 2]
    # Edge cases: empty array, single elements
    assert mod.sort_colors([]) == []
    assert mod.sort_colors([0]) == [0]
    assert mod.sort_colors([2]) == [2]
    # In place: the same list object is sorted
    data = [1, 2, 0]
    assert mod.sort_colors(data) is data and data == [0, 1, 2]
    # No-solution input: a value outside {0, 1, 2}
    try:
        mod.sort_colors([0, 3, 1])
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for value 3")


def test_combination_sum_iv():
    mod = load("dynamic_programming/combination_sum_iv.py")
    assert mod.combination_sum4([1, 2, 3], 4) == 7
    assert mod.combination_sum4([9], 3) == 0
    assert mod.combination_sum4([1, 2], 3) == 3
    assert mod.combination_sum4([2], 4) == 1
    # Edge cases: empty nums, zero target (the empty sequence)
    assert mod.combination_sum4([], 5) == 0
    assert mod.combination_sum4([1, 2, 3], 0) == 1
    assert mod.combination_sum4([], 0) == 1
    # No-solution inputs: negative target, non-positive values
    for bad_nums, bad_target in [([1], -1), ([0, 1], 3), ([-2], 4)]:
        try:
            mod.combination_sum4(bad_nums, bad_target)
        except ValueError:
            pass
        else:
            raise AssertionError(
                f"expected ValueError for {bad_nums}, target={bad_target}"
            )


def test_alien_dictionary():
    mod = load("graphs/alien_dictionary.py")
    assert mod.alien_order(["wrt", "wrf", "er", "ett", "rftt"]) == "wertf"
    assert mod.alien_order(["z", "x"]) == "zx"
    assert mod.alien_order(["a", "b", "c"]) == "abc"
    assert mod.alien_order(["ab", "abc"]) == "abc"
    # Constraints b<d<a<c force a single order here
    assert mod.alien_order(["baa", "abcd", "abca", "cab", "cad"]) == "bdac"
    # Edge cases: empty list, single word, repeated letters, empty word
    assert mod.alien_order([]) == ""
    assert mod.alien_order(["abc"]) == "abc"
    assert mod.alien_order(["aab"]) == "ab"
    assert mod.alien_order(["", "a"]) == "a"
    # No-solution inputs: cycle, longer word before its own prefix
    assert mod.alien_order(["z", "x", "z"]) == ""
    assert mod.alien_order(["abc", "ab"]) == ""
    assert mod.alien_order(["a", ""]) == ""


def test_lfu_cache():
    mod = load("design/lfu_cache.py")
    cache = mod.LFUCache(2)
    cache.put(1, 1)
    cache.put(2, 2)
    assert cache.get(1) == 1
    cache.put(3, 3)  # evicts 2 (least frequently used)
    assert cache.get(2) == -1
    assert cache.get(3) == 3
    cache.put(4, 4)  # evicts 1 (tied frequency, least recent)
    assert cache.get(1) == -1
    assert cache.get(3) == 3
    assert cache.get(4) == 4
    # Updating an existing key counts as a use and spares it eviction
    cache.put(3, 30)
    cache.put(5, 5)  # evicts 4, now the least frequently used
    assert cache.get(4) == -1
    assert cache.get(3) == 30
    assert cache.get(5) == 5
    # Edge cases: zero capacity stores nothing; capacity one; absent key
    empty = mod.LFUCache(0)
    empty.put(1, 1)
    assert empty.get(1) == -1
    single = mod.LFUCache(1)
    assert single.get(9) == -1
    single.put(1, 10)
    single.put(1, 20)
    assert single.get(1) == 20
    single.put(2, 30)
    assert single.get(1) == -1
    assert single.get(2) == 30
    # No-solution input: negative capacity
    try:
        mod.LFUCache(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for capacity -1")


def test_swim_in_rising_water():
    mod = load("advanced_graphs/swim_in_rising_water.py")
    assert mod.swim_in_water([[0, 2], [1, 3]]) == 3
    assert mod.swim_in_water(
        [
            [0, 1, 2, 3, 4],
            [24, 23, 22, 21, 5],
            [12, 13, 14, 15, 16],
            [11, 17, 18, 19, 20],
            [10, 9, 8, 7, 6],
        ]
    ) == 16
    assert mod.swim_in_water([[5, 1], [1, 1]]) == 5
    assert mod.swim_in_water([[0, 9, 9], [1, 9, 9], [2, 3, 4]]) == 4
    assert mod.swim_in_water([[7]]) == 7
    assert mod.swim_in_water([[0]]) == 0
    for bad in ([], [[1, 2]], [[1], [2, 3]]):
        try:
            mod.swim_in_water(bad)
        except ValueError:
            pass
        else:
            raise AssertionError(f"expected ValueError for {bad}")


def test_longest_increasing_path_in_a_matrix():
    mod = load("dynamic_programming/longest_increasing_path_in_a_matrix.py")
    assert mod.longest_increasing_path([[9, 9, 4], [6, 6, 8], [2, 1, 1]]) == 4
    assert mod.longest_increasing_path([[3, 4, 5], [3, 2, 6], [2, 2, 1]]) == 4
    assert mod.longest_increasing_path([[1, 1], [1, 1]]) == 1
    assert mod.longest_increasing_path([[1, 2, 3], [6, 5, 4], [7, 8, 9]]) == 9
    assert mod.longest_increasing_path([[1, 2, 4, 3]]) == 3
    assert mod.longest_increasing_path([[4], [3], [2], [1]]) == 4
    assert mod.longest_increasing_path([]) == 0
    assert mod.longest_increasing_path([[]]) == 0
    assert mod.longest_increasing_path([[1]]) == 1
    try:
        mod.longest_increasing_path([[1, 2], [3]])
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for ragged matrix")


def test_find_first_and_last_position():
    mod = load("binary_search/find_first_and_last_position.py")
    assert mod.search_range([5, 7, 7, 8, 8, 10], 8) == [3, 4]
    assert mod.search_range([5, 7, 7, 8, 8, 10], 5) == [0, 0]
    assert mod.search_range([5, 7, 7, 8, 8, 10], 10) == [5, 5]
    assert mod.search_range([2, 2, 2, 2], 2) == [0, 3]
    assert mod.search_range([-3, -1, -1, 0, 4], -1) == [1, 2]
    # Edge cases: empty, single hit, single miss
    assert mod.search_range([], 0) == [-1, -1]
    assert mod.search_range([1], 1) == [0, 0]
    assert mod.search_range([1], 2) == [-1, -1]
    # No-solution: between values, below all, above all
    assert mod.search_range([5, 7, 7, 8, 8, 10], 6) == [-1, -1]
    assert mod.search_range([5, 7, 7], 1) == [-1, -1]
    assert mod.search_range([5, 7, 7], 99) == [-1, -1]


def test_house_robber_iii():
    mod = load("trees/house_robber_iii.py")
    assert mod.rob(mod.build_tree([3, 2, 3, None, 3, None, 1])) == 7
    assert mod.rob(mod.build_tree([3, 4, 5, 1, 3, None, 1])) == 9
    assert mod.rob(mod.build_tree([4, 1, None, 2, None, 3])) == 7
    assert mod.rob(mod.build_tree([2, None, 3, None, 4, None, 5])) == 8
    assert mod.rob(mod.build_tree([4, 1, 1, 2, 2, 2, 2])) == 12  # root + grandchildren
    # Edge cases: empty tree, single house, nothing worth robbing
    assert mod.rob(None) == 0
    assert mod.rob(mod.build_tree([])) == 0
    assert mod.rob(mod.build_tree([7])) == 7
    assert mod.rob(mod.build_tree([0, 0, 0])) == 0
    assert mod.rob(mod.build_tree([-5, -1, -2])) == 0


def test_reconstruct_itinerary():
    mod = load("advanced_graphs/reconstruct_itinerary.py")
    assert mod.find_itinerary([["MUC", "LHR"], ["JFK", "MUC"], ["SFO", "SJC"], ["LHR", "SFO"]]) == ["JFK", "MUC", "LHR", "SFO", "SJC"]
    assert mod.find_itinerary([["JFK", "SFO"], ["JFK", "ATL"], ["SFO", "ATL"], ["ATL", "JFK"], ["ATL", "SFO"]]) == ["JFK", "ATL", "JFK", "SFO", "ATL", "SFO"]
    assert mod.find_itinerary([["JFK", "KUL"], ["JFK", "NRT"], ["NRT", "JFK"]]) == ["JFK", "NRT", "JFK", "KUL"]
    # Edge cases: no tickets, single ticket, round trip
    assert mod.find_itinerary([]) == []
    assert mod.find_itinerary([["JFK", "AAA"]]) == ["JFK", "AAA"]
    assert mod.find_itinerary([["JFK", "AAA"], ["AAA", "JFK"]]) == ["JFK", "AAA", "JFK"]
    # No-solution: tickets disconnected from JFK
    assert mod.find_itinerary([["AAA", "BBB"]]) == []


def test_reverse_nodes_in_k_group():
    mod = load("linked_list/reverse_nodes_in_k_group.py")
    run = lambda vals, k: mod.list_to_array(mod.reverse_k_group(mod.build_list(vals), k))
    assert run([1, 2, 3, 4, 5], 2) == [2, 1, 4, 3, 5]
    assert run([1, 2, 3, 4, 5], 3) == [3, 2, 1, 4, 5]
    assert run([1, 2, 3, 4, 5, 6], 3) == [3, 2, 1, 6, 5, 4]
    assert run([1, 2, 3, 4], 4) == [4, 3, 2, 1]
    assert run([1, 2, 3], 1) == [1, 2, 3]
    # Edge cases: empty, single, k larger than list (no full group)
    assert mod.reverse_k_group(None, 2) is None
    assert run([1], 2) == [1]
    assert run([1, 2], 5) == [1, 2]


def test_is_graph_bipartite():
    mod = load("graphs/is_graph_bipartite.py")
    assert mod.is_bipartite([[1, 2, 3], [0, 2], [0, 1, 3], [0, 2]]) is False
    assert mod.is_bipartite([[1, 3], [0, 2], [1, 3], [0, 2]]) is True
    assert mod.is_bipartite([[1, 2], [0, 2], [0, 1]]) is False
    assert mod.is_bipartite([[1], [0, 2], [1, 3], [2, 4], [3]]) is True
    # Disconnected components are checked independently
    assert mod.is_bipartite([[1], [0], [3, 4], [2, 4], [2, 3]]) is False
    assert mod.is_bipartite([[1], [0], [3], [2]]) is True
    # Edge cases: empty, single, isolated nodes, self-loop
    assert mod.is_bipartite([]) is True
    assert mod.is_bipartite([[]]) is True
    assert mod.is_bipartite([[], [], []]) is True
    assert mod.is_bipartite([[0]]) is False
    # No-solution input: neighbour label out of range
    try:
        mod.is_bipartite([[1], [5]])
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for out-of-range neighbour")


def test_coin_change_ii():
    mod = load("dynamic_programming/coin_change_ii.py")
    assert mod.coin_change_ii(5, [1, 2, 5]) == 4
    assert mod.coin_change_ii(3, [2]) == 0
    assert mod.coin_change_ii(10, [10]) == 1
    assert mod.coin_change_ii(4, [1, 2, 3]) == 4
    assert mod.coin_change_ii(100, [1, 2, 5, 10, 20, 50, 100]) == 4563
    assert mod.coin_change_ii(5, [1, 1, 2, 5, 5]) == 4
    # Edge cases: zero amount, no coins, single coin
    assert mod.coin_change_ii(0, [1, 2, 5]) == 1
    assert mod.coin_change_ii(0, []) == 1
    assert mod.coin_change_ii(5, []) == 0
    assert mod.coin_change_ii(1, [1]) == 1
    # No-solution inputs: negative amount, non-positive coin
    for bad_amount, bad_coins in [(-1, [1]), (5, [0]), (5, [1, -2])]:
        try:
            mod.coin_change_ii(bad_amount, bad_coins)
        except ValueError:
            pass
        else:
            raise AssertionError(f"expected ValueError for {bad_amount}, {bad_coins}")


def test_min_cost_to_connect_all_points():
    mod = load("advanced_graphs/min_cost_to_connect_all_points.py")
    assert mod.min_cost_connect_points([[0, 0], [2, 2], [3, 10], [5, 2], [7, 0]]) == 20
    assert mod.min_cost_connect_points([[3, 12], [-2, 5], [-4, 1]]) == 18
    assert mod.min_cost_connect_points([[0, 0], [1, 1], [1, 0], [-1, 1]]) == 4
    # Edge cases: empty, single point, duplicates connect at zero cost
    assert mod.min_cost_connect_points([]) == 0
    assert mod.min_cost_connect_points([[5, 5]]) == 0
    assert mod.min_cost_connect_points([[1, 1], [1, 1], [1, 1]]) == 0
    assert mod.min_cost_connect_points([[0, 0], [0, 3]]) == 3
    # No-solution input: malformed point
    try:
        mod.min_cost_connect_points([[0, 0], [1]])
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for malformed point")


def test_subarray_sum_equals_k():
    mod = load("hashmaps/subarray_sum_equals_k.py")
    assert mod.subarray_sum([1, 1, 1], 2) == 2
    assert mod.subarray_sum([1, 2, 3], 3) == 2
    assert mod.subarray_sum([1, -1, 0], 0) == 3
    assert mod.subarray_sum([3, 4, 7, 2, -3, 1, 4, 2], 7) == 4
    # Edge cases: empty, single element hit and miss, all zeros
    assert mod.subarray_sum([], 0) == 0
    assert mod.subarray_sum([5], 5) == 1
    assert mod.subarray_sum([5], 4) == 0
    assert mod.subarray_sum([0, 0, 0], 0) == 6
    # No-solution case: no subarray reaches k
    assert mod.subarray_sum([1, 2, 3], 100) == 0
    assert mod.subarray_sum([-1, -2, -3], 1) == 0


def test_walls_and_gates():
    mod = load("graphs/walls_and_gates.py")
    inf = mod.INF
    grid = [[inf, -1, 0, inf], [inf, inf, inf, -1],
            [inf, -1, inf, -1], [0, -1, inf, inf]]
    assert mod.walls_and_gates(grid) == [[3, -1, 0, 1], [2, 2, 1, -1],
                                         [1, -1, 2, -1], [0, -1, 3, 4]]
    assert grid[0][0] == inf  # input untouched
    # Edge cases: empty, single gate, single room
    assert mod.walls_and_gates([]) == []
    assert mod.walls_and_gates([[0]]) == [[0]]
    assert mod.walls_and_gates([[inf, 0, inf]]) == [[1, 0, 1]]
    # No-solution cases: no gate, or walled off from every gate
    assert mod.walls_and_gates([[inf]]) == [[inf]]
    assert mod.walls_and_gates([[inf, -1, 0]]) == [[inf, -1, 0]]


def test_maximal_square():
    mod = load("dynamic_programming/maximal_square.py")
    assert mod.maximal_square([["1", "0", "1", "0", "0"],
                               ["1", "0", "1", "1", "1"],
                               ["1", "1", "1", "1", "1"],
                               ["1", "0", "0", "1", "0"]]) == 4
    assert mod.maximal_square([["0", "1"], ["1", "0"]]) == 1
    assert mod.maximal_square([["1"] * 3] * 3) == 9
    # Edge cases: empty, single cells
    assert mod.maximal_square([]) == 0
    assert mod.maximal_square([["1"]]) == 1
    assert mod.maximal_square([["0"]]) == 0
    # No-solution case: no ones at all
    assert mod.maximal_square([["0", "0"], ["0", "0"]]) == 0


def test_flatten_binary_tree_to_linked_list():
    mod = load("trees/flatten_binary_tree_to_linked_list.py")

    def run(values):
        root = mod.build_tree(values)
        mod.flatten(root)
        return mod.to_list(root)

    assert run([1, 2, 5, 3, 4, None, 6]) == [1, 2, 3, 4, 5, 6]
    assert run([1, 2, 3]) == [1, 2, 3]
    # Left-only and right-only chains keep pre-order
    assert run([1, 2, None, 3]) == [1, 2, 3]
    assert run([1, None, 2, None, 3]) == [1, 2, 3]
    # Edge cases: empty, single
    assert run([]) == []
    assert run([0]) == [0]
    mod.flatten(None)  # no-op, must not raise


def test_top_k_frequent_words():
    mod = load("heap/top_k_frequent_words.py")
    assert mod.top_k_frequent(
        ["i", "love", "leetcode", "i", "love", "coding"], 2) == ["i", "love"]
    assert mod.top_k_frequent(
        ["the", "day", "is", "sunny", "the", "the", "the",
         "sunny", "is", "is"], 4) == ["the", "is", "sunny", "day"]
    # Ties break lexicographically ascending
    assert mod.top_k_frequent(["b", "a", "b", "a", "c"], 3) == ["a", "b", "c"]
    assert mod.top_k_frequent(["b", "a"], 1) == ["a"]
    # Edge cases: empty, single, k=0, k larger than distinct count
    assert mod.top_k_frequent([], 2) == []
    assert mod.top_k_frequent(["a"], 1) == ["a"]
    assert mod.top_k_frequent(["a", "b"], 0) == []
    assert mod.top_k_frequent(["x", "y"], 5) == ["x", "y"]
    # No-solution input: negative k
    try:
        mod.top_k_frequent(["a"], -1)
    except ValueError:
        pass
    else:
        raise AssertionError("expected ValueError for negative k")


def test_binary_tree_paths():
    mod = load("trees/binary_tree_paths.py")
    assert mod.binary_tree_paths(mod.build_tree([1, 2, 3, None, 5])) == [
        "1->2->5", "1->3"]
    assert mod.binary_tree_paths(mod.build_tree([1, 2, 3, 4, 5, 6, 7])) == [
        "1->2->4", "1->2->5", "1->3->6", "1->3->7"]
    # One-sided chains produce a single path; negatives format plainly
    assert mod.binary_tree_paths(mod.build_tree([1, 2, None, 3])) == ["1->2->3"]
    assert mod.binary_tree_paths(mod.build_tree([-1, -2, 3])) == ["-1->-2", "-1->3"]
    # Edge cases: empty, single
    assert mod.binary_tree_paths(None) == []
    assert mod.binary_tree_paths(mod.build_tree([])) == []
    assert mod.binary_tree_paths(mod.build_tree([0])) == ["0"]


def test_minimum_size_subarray_sum():
    mod = load("sliding_window/minimum_size_subarray_sum.py")
    assert mod.min_sub_array_len(7, [2, 3, 1, 2, 4, 3]) == 2
    assert mod.min_sub_array_len(4, [1, 4, 4]) == 1
    assert mod.min_sub_array_len(15, [1, 2, 3, 4, 5]) == 5
    assert mod.min_sub_array_len(6, [10, 2, 3]) == 1
    # Edge cases: empty, single, target already met by one element
    assert mod.min_sub_array_len(5, []) == 0
    assert mod.min_sub_array_len(5, [5]) == 1
    assert mod.min_sub_array_len(1, [1]) == 1
    # No-solution case: total sum below target
    assert mod.min_sub_array_len(11, [1, 1, 1, 1, 1, 1, 1, 1]) == 0
    # Non-positive values break the monotonic window: rejected
    for bad in ([1, -1, 3], [0, 5]):
        try:
            mod.min_sub_array_len(3, bad)
        except ValueError:
            pass
        else:
            raise AssertionError("expected ValueError for non-positive nums")


def test_evaluate_division():
    mod = load("graphs/evaluate_division.py")
    assert mod.calc_equation(
        [["a", "b"], ["b", "c"]], [2.0, 3.0],
        [["a", "c"], ["b", "a"], ["a", "e"], ["a", "a"], ["x", "x"]],
    ) == [6.0, 0.5, -1.0, 1.0, -1.0]
    assert mod.calc_equation(
        [["a", "b"], ["b", "c"], ["bc", "cd"]], [1.5, 2.5, 5.0],
        [["a", "c"], ["c", "b"], ["bc", "cd"], ["cd", "bc"]],
    ) == [3.75, 0.4, 5.0, 0.2]
    # Edge cases: no equations, disconnected components, unknown vars
    assert mod.calc_equation([], [], [["a", "b"]]) == [-1.0]
    assert mod.calc_equation(
        [["a", "b"], ["c", "d"]], [2.0, 4.0], [["a", "d"]]) == [-1.0]
    assert mod.calc_equation([["a", "b"]], [2.0], []) == []


def test_best_time_to_buy_and_sell_stock_with_cooldown():
    mod = load(
        "dynamic_programming/"
        "best_time_to_buy_and_sell_stock_with_cooldown.py")
    assert mod.max_profit_cooldown([1, 2, 3, 0, 2]) == 3
    assert mod.max_profit_cooldown([1, 2, 4]) == 3
    assert mod.max_profit_cooldown([1, 2, 3, 4, 5]) == 4
    # Cooldown actually binds: without it [1,3,2,4] would allow 2+2
    assert mod.max_profit_cooldown([1, 3, 2, 4]) == 3
    # Edge cases: empty, single, strictly falling
    assert mod.max_profit_cooldown([]) == 0
    assert mod.max_profit_cooldown([1]) == 0
    assert mod.max_profit_cooldown([5, 4, 3, 2, 1]) == 0


def test_path_sum_iii():
    mod = load("trees/path_sum_iii.py")
    tree = mod.build_tree([10, 5, -3, 3, 2, None, 11, 3, -2, None, 1])
    assert mod.path_sum(tree, 8) == 3
    assert mod.path_sum(
        mod.build_tree([5, 4, 8, 11, None, 13, 4, 7, 2,
                        None, None, 5, 1]), 22) == 3
    # Negative values: paths may start below the root
    assert mod.path_sum(mod.build_tree([1, -2, -3]), -1) == 1
    # Edge cases: empty, single match, single miss
    assert mod.path_sum(None, 0) == 0
    assert mod.path_sum(mod.build_tree([1]), 1) == 1
    assert mod.path_sum(mod.build_tree([1]), 2) == 0


def test_find_k_pairs_with_smallest_sums():
    mod = load("heap/find_k_pairs_with_smallest_sums.py")
    assert mod.k_smallest_pairs([1, 7, 11], [2, 4, 6], 3) == [
        [1, 2], [1, 4], [1, 6]]
    assert mod.k_smallest_pairs([1, 1, 2], [1, 2, 3], 2) == [[1, 1], [1, 1]]
    # k larger than the total number of pairs returns all of them
    assert mod.k_smallest_pairs([1, 2], [3], 3) == [[1, 3], [2, 3]]
    assert mod.k_smallest_pairs([-2, 0], [-1, 5], 3) == [
        [-2, -1], [0, -1], [-2, 5]]
    # Edge cases: empty input, k=0
    assert mod.k_smallest_pairs([], [1], 1) == []
    assert mod.k_smallest_pairs([1], [], 1) == []
    assert mod.k_smallest_pairs([1], [2], 0) == []


def test_max_consecutive_ones_iii():
    mod = load("sliding_window/max_consecutive_ones_iii.py")
    assert mod.longest_ones([1, 1, 1, 0, 0, 0, 1, 1, 1, 1, 0], 2) == 6
    assert mod.longest_ones(
        [0, 0, 1, 1, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0, 0, 1, 1, 1, 1], 3) == 10
    # Edge cases: empty, k=0 with no ones, k covering every zero
    assert mod.longest_ones([], 2) == 0
    assert mod.longest_ones([0, 0, 0], 0) == 0
    assert mod.longest_ones([0, 0, 0], 5) == 3
    assert mod.longest_ones([1, 1, 1], 0) == 3


def test_capacity_to_ship_packages():
    mod = load("binary_search/capacity_to_ship_packages.py")
    assert mod.ship_within_days([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 5) == 15
    assert mod.ship_within_days([3, 2, 2, 4, 1, 4], 3) == 6
    assert mod.ship_within_days([1, 2, 3, 1, 1], 4) == 3
    # One day forces capacity = total; many days allow the heaviest item
    assert mod.ship_within_days([1, 2, 3], 1) == 6
    assert mod.ship_within_days([1, 2, 3], 3) == 3
    # Edge cases: empty, single package
    assert mod.ship_within_days([], 3) == 0
    assert mod.ship_within_days([10], 1) == 10


def test_insert_delete_getrandom():
    mod = load("design/insert_delete_getrandom.py")
    s = mod.RandomizedSet(seed=42)
    assert s.insert(1) is True
    assert s.remove(2) is False
    assert s.insert(2) is True
    assert s.get_random() in (1, 2)
    assert s.remove(1) is True
    assert s.insert(2) is False
    assert s.get_random() == 2
    # Removing the last-inserted element and re-inserting works
    assert s.remove(2) is True
    assert len(s) == 0
    assert s.insert(2) is True
    assert s.get_random() == 2
    # Swap-with-last keeps every remaining element reachable
    t = mod.RandomizedSet(seed=7)
    for value in range(10):
        assert t.insert(value) is True
    for value in (0, 5, 9):
        assert t.remove(value) is True
    assert len(t) == 7
    assert {t.get_random() for _ in range(200)} <= set(range(10)) - {0, 5, 9}
    # Empty set: get_random raises
    try:
        mod.RandomizedSet().get_random()
    except IndexError:
        pass
    else:
        raise AssertionError("expected IndexError on empty set")


def test_minimum_number_of_arrows_to_burst_balloons():
    mod = load("intervals/minimum_number_of_arrows_to_burst_balloons.py")
    assert mod.find_min_arrow_shots(
        [[10, 16], [2, 8], [1, 6], [7, 12]]) == 2
    assert mod.find_min_arrow_shots([[1, 2], [3, 4], [5, 6], [7, 8]]) == 4
    # Touching intervals share an arrow at the shared endpoint
    assert mod.find_min_arrow_shots([[1, 2], [2, 3], [3, 4], [4, 5]]) == 2
    assert mod.find_min_arrow_shots([[1, 10], [2, 3], [4, 5]]) == 2
    # Edge cases: empty, single point balloon
    assert mod.find_min_arrow_shots([]) == 0
    assert mod.find_min_arrow_shots([[5, 5]]) == 1


def test_subsets_ii():
    mod = load("backtracking/subsets_ii.py")
    assert sorted(mod.subsets_with_dup([1, 2, 2])) == sorted(
        [[], [1], [1, 2], [1, 2, 2], [2], [2, 2]])
    assert sorted(mod.subsets_with_dup([4, 4, 4, 1, 4])) == sorted([
        [], [1], [1, 4], [1, 4, 4], [1, 4, 4, 4], [1, 4, 4, 4, 4],
        [4], [4, 4], [4, 4, 4], [4, 4, 4, 4]])
    # No duplicates in the output even with heavy repetition
    result = mod.subsets_with_dup([2, 2, 2])
    assert sorted(result) == [[], [2], [2, 2], [2, 2, 2]]
    # Edge cases: empty, single
    assert mod.subsets_with_dup([]) == [[]]
    assert mod.subsets_with_dup([0]) == [[], [0]]


def test_add_two_numbers():
    mod = load("linked_list/add_two_numbers.py")
    assert mod.list_to_array(mod.add_two_numbers(
        mod.build_list([2, 4, 3]), mod.build_list([5, 6, 4]))) == [7, 0, 8]
    assert mod.list_to_array(mod.add_two_numbers(
        mod.build_list([9, 9, 9, 9, 9, 9, 9]),
        mod.build_list([9, 9, 9, 9]))) == [8, 9, 9, 9, 0, 0, 0, 1]
    # Edge cases: zeros, one side empty, both empty
    assert mod.list_to_array(mod.add_two_numbers(
        mod.build_list([0]), mod.build_list([0]))) == [0]
    assert mod.list_to_array(
        mod.add_two_numbers(mod.build_list([5]), None)) == [5]
    assert mod.add_two_numbers(None, None) is None


def test_basic_calculator_ii():
    mod = load("stack/basic_calculator_ii.py")
    assert mod.calculate("3+2*2") == 7
    assert mod.calculate(" 3/2 ") == 1
    assert mod.calculate(" 3+5 / 2 ") == 5
    assert mod.calculate("14-3/2") == 13
    assert mod.calculate("2*3+4*5") == 26
    # Division truncates toward zero, including for negatives
    assert mod.calculate("0-7/2") == -3
    # Edge cases: single number, zero result
    assert mod.calculate("42") == 42
    assert mod.calculate("1-1") == 0


def test_replace_words():
    mod = load("tries/replace_words.py")
    assert mod.replace_words(
        ["cat", "bat", "rat"],
        "the cattle was rattled by the battery",
    ) == "the cat was rat by the bat"
    assert mod.replace_words(
        ["a", "b", "c"], "aadsfasf absbs bbab cadsfafs") == "a a b c"
    # Shortest root wins when several roots prefix the same word
    assert mod.replace_words(["catt", "cat"], "cattle") == "cat"
    # Edge cases: empty dictionary, empty sentence, no match
    assert mod.replace_words([], "nothing changes") == "nothing changes"
    assert mod.replace_words(["cat"], "") == ""
    assert mod.replace_words(["dog"], "cat bird") == "cat bird"


def test_longest_valid_parentheses():
    mod = load("stack/longest_valid_parentheses.py")
    assert mod.longest_valid_parentheses("(()") == 2
    assert mod.longest_valid_parentheses(")()())") == 4
    assert mod.longest_valid_parentheses("()(())") == 6
    assert mod.longest_valid_parentheses("()(()") == 2
    # Edge cases: empty, single, no valid substring
    assert mod.longest_valid_parentheses("") == 0
    assert mod.longest_valid_parentheses("(") == 0
    assert mod.longest_valid_parentheses(")))(((") == 0


def test_rotate_list():
    mod = load("linked_list/rotate_list.py")
    assert mod.list_to_array(
        mod.rotate_right(mod.build_list([1, 2, 3, 4, 5]), 2)) == [4, 5, 1, 2, 3]
    assert mod.list_to_array(
        mod.rotate_right(mod.build_list([0, 1, 2]), 4)) == [2, 0, 1]
    # Edge cases: empty, single, k = 0, k a multiple of the length
    assert mod.rotate_right(None, 3) is None
    assert mod.list_to_array(mod.rotate_right(mod.build_list([1]), 99)) == [1]
    assert mod.list_to_array(mod.rotate_right(mod.build_list([1, 2]), 0)) == [1, 2]
    assert mod.list_to_array(mod.rotate_right(mod.build_list([1, 2, 3]), 6)) == [1, 2, 3]


def test_maximum_xor_of_two_numbers():
    mod = load("tries/maximum_xor_of_two_numbers.py")
    assert mod.find_maximum_xor([3, 10, 5, 25, 2, 8]) == 28
    assert mod.find_maximum_xor(
        [14, 70, 53, 83, 49, 91, 36, 80, 92, 51, 66, 70]) == 127
    assert mod.find_maximum_xor([8, 10, 2]) == 10
    # Edge cases: empty, single, identical pair, zeros
    assert mod.find_maximum_xor([]) == 0
    assert mod.find_maximum_xor([0]) == 0
    assert mod.find_maximum_xor([5, 5]) == 0
    assert mod.find_maximum_xor([0, 0, 0]) == 0


def test_reorganize_string():
    mod = load("heap/reorganize_string.py")
    assert mod.reorganize_string("aab") == "aba"
    # No-solution: one character outnumbers all others combined + 1
    assert mod.reorganize_string("aaab") == ""
    assert mod.reorganize_string("aa") == ""
    # Edge cases: empty, single, already valid
    assert mod.reorganize_string("") == ""
    assert mod.reorganize_string("a") == "a"
    assert mod.reorganize_string("ab") in ("ab", "ba")
    # Larger case: same multiset, no equal neighbours
    out = mod.reorganize_string("aabbccddeeff")
    assert sorted(out) == list("aabbccddeeff")
    assert all(out[i] != out[i + 1] for i in range(len(out) - 1))


def test_unique_paths_ii():
    mod = load("dynamic_programming/unique_paths_ii.py")
    assert mod.unique_paths_with_obstacles(
        [[0, 0, 0], [0, 1, 0], [0, 0, 0]]) == 2
    assert mod.unique_paths_with_obstacles([[0, 1], [0, 0]]) == 1
    # No-solution: a full obstacle row / blocked start or finish
    assert mod.unique_paths_with_obstacles([[0, 0], [1, 1], [0, 0]]) == 0
    assert mod.unique_paths_with_obstacles([[1, 0], [0, 0]]) == 0
    assert mod.unique_paths_with_obstacles([[0, 0], [0, 1]]) == 0
    # Edge cases: empty, single free cell, single obstacle, no obstacles
    assert mod.unique_paths_with_obstacles([]) == 0
    assert mod.unique_paths_with_obstacles([[0]]) == 1
    assert mod.unique_paths_with_obstacles([[1]]) == 0
    assert mod.unique_paths_with_obstacles(
        [[0, 0, 0], [0, 0, 0], [0, 0, 0]]) == 6


def test_find_the_duplicate_number():
    mod = load("two_pointers/find_the_duplicate_number.py")
    assert mod.find_duplicate([1, 3, 4, 2, 2]) == 2
    assert mod.find_duplicate([3, 1, 3, 4, 2]) == 3
    # Edge cases: smallest input, value repeated many times, dup at ends
    assert mod.find_duplicate([1, 1]) == 1
    assert mod.find_duplicate([2, 2, 2, 2, 2]) == 2
    assert mod.find_duplicate([2, 5, 9, 6, 9, 3, 8, 9, 7, 1]) == 9
    # Input array is left unmodified
    nums = [1, 3, 4, 2, 2]
    mod.find_duplicate(nums)
    assert nums == [1, 3, 4, 2, 2]


def test_burst_balloons():
    mod = load("advanced_dp/burst_balloons.py")
    assert mod.max_coins([3, 1, 5, 8]) == 167
    assert mod.max_coins([1, 5]) == 10
    # Edge cases: empty, single, all ones, zeros earn nothing extra
    assert mod.max_coins([]) == 0
    assert mod.max_coins([5]) == 5
    assert mod.max_coins([1, 1, 1]) == 3
    assert mod.max_coins([0, 0]) == 0
    assert mod.max_coins([2, 3, 4]) == 36


def test_shortest_path_in_binary_matrix():
    mod = load("graphs/shortest_path_in_binary_matrix.py")
    assert mod.shortest_path_binary_matrix([[0, 1], [1, 0]]) == 2
    assert mod.shortest_path_binary_matrix(
        [[0, 0, 0], [1, 1, 0], [1, 1, 0]]) == 4
    # No-solution: blocked start, blocked target, walled-off target
    assert mod.shortest_path_binary_matrix([[1, 0], [0, 0]]) == -1
    assert mod.shortest_path_binary_matrix([[0, 0], [0, 1]]) == -1
    assert mod.shortest_path_binary_matrix(
        [[0, 1, 1], [1, 1, 1], [1, 1, 0]]) == -1
    # Edge cases: empty, single clear/blocked, open grid uses diagonals
    assert mod.shortest_path_binary_matrix([]) == -1
    assert mod.shortest_path_binary_matrix([[0]]) == 1
    assert mod.shortest_path_binary_matrix([[1]]) == -1
    assert mod.shortest_path_binary_matrix(
        [[0, 0, 0], [0, 0, 0], [0, 0, 0]]) == 3


def test_maximum_frequency_stack():
    mod = load("design/maximum_frequency_stack.py")
    stack = mod.FreqStack()
    for value in (5, 7, 5, 7, 4, 5):
        stack.push(value)
    assert [stack.pop() for _ in range(4)] == [5, 7, 5, 4]
    assert [stack.pop(), stack.pop()] == [7, 5]
    # Edge cases: single element, all distinct (pure LIFO), re-push
    single = mod.FreqStack()
    single.push(42)
    assert single.pop() == 42
    distinct = mod.FreqStack()
    for value in (1, 2, 3):
        distinct.push(value)
    assert [distinct.pop() for _ in range(3)] == [3, 2, 1]
    distinct.push(9)
    distinct.push(9)
    distinct.push(8)
    assert [distinct.pop() for _ in range(3)] == [9, 8, 9]


def test_open_the_lock():
    mod = load("graphs/open_the_lock.py")
    assert mod.open_lock(
        ["0201", "0101", "0102", "1212", "2002"], "0202") == 6
    assert mod.open_lock(["8888"], "0009") == 1
    # No-solution: target boxed in by deadends, deadend start
    assert mod.open_lock(
        ["8887", "8889", "8878", "8898", "8788", "8988", "7888",
         "9888"], "8888") == -1
    assert mod.open_lock(["0000"], "1234") == -1
    assert mod.open_lock(["0000"], "0000") == -1
    # Edge cases: already at target, no deadends, wrap-around move
    assert mod.open_lock([], "0000") == 0
    assert mod.open_lock([], "0001") == 1
    assert mod.open_lock([], "9999") == 4


def test_snakes_and_ladders():
    mod = load("graphs/snakes_and_ladders.py")
    classic = [
        [-1, -1, -1, -1, -1, -1],
        [-1, -1, -1, -1, -1, -1],
        [-1, -1, -1, -1, -1, -1],
        [-1, 35, -1, -1, 13, -1],
        [-1, -1, -1, -1, -1, -1],
        [-1, 15, -1, -1, -1, -1],
    ]
    assert mod.snakes_and_ladders(classic) == 4
    # Ladder straight to the target, and a snake forcing a detour
    assert mod.snakes_and_ladders([[-1, -1, -1], [-1, -1, -1],
                                   [-1, 9, -1]]) == 1
    assert mod.snakes_and_ladders([[-1, -1], [-1, -1]]) == 1
    # No-solution: every square reachable from 1 snakes back to 1
    assert mod.snakes_and_ladders([[1, 1, 1], [1, 1, 1],
                                   [-1, 1, 1]]) == -1
    # Edge cases: empty board, single square already at the target
    assert mod.snakes_and_ladders([]) == -1
    assert mod.snakes_and_ladders([[-1]]) == 0


def test_binary_tree_cameras():
    mod = load("trees/binary_tree_cameras.py")
    assert mod.min_camera_cover(mod.build_tree([0, 0, None, 0, 0])) == 1
    assert mod.min_camera_cover(mod.build_tree(
        [0, 0, None, 0, None, 0, None, None, 0])) == 2
    # Edge cases: empty tree, single node, root with both children
    assert mod.min_camera_cover(None) == 0
    assert mod.min_camera_cover(mod.build_tree([0])) == 1
    assert mod.min_camera_cover(mod.build_tree([0, 0, 0])) == 1
    # Chains: 3 nodes need 1 camera, 4-5 nodes need 2
    chain3 = mod.build_tree([0, 0, None, 0])
    assert mod.min_camera_cover(chain3) == 1
    chain5 = mod.build_tree([0, 0, None, 0, None, 0, None, 0])
    assert mod.min_camera_cover(chain5) == 2
    # Full tree of 7: cameras on both children of the root
    assert mod.min_camera_cover(
        mod.build_tree([0, 0, 0, 0, 0, 0, 0])) == 2


def test_find_eventual_safe_states():
    mod = load("graphs/find_eventual_safe_states.py")
    assert mod.eventual_safe_nodes(
        [[1, 2], [2, 3], [5], [0], [5], [], []]) == [2, 4, 5, 6]
    assert mod.eventual_safe_nodes(
        [[1, 2, 3, 4], [1, 2], [3, 4], [0, 4], []]) == [4]
    # Edge cases: empty, single terminal, self-loop (no safe nodes)
    assert mod.eventual_safe_nodes([]) == []
    assert mod.eventual_safe_nodes([[]]) == [0]
    assert mod.eventual_safe_nodes([[0]]) == []
    # Pure cycle: nothing safe; chain into terminal: everything safe
    assert mod.eventual_safe_nodes([[1], [2], [0]]) == []
    assert mod.eventual_safe_nodes([[1], [2], []]) == [0, 1, 2]
    # Node pointing into a cycle is unsafe even with a terminal branch
    assert mod.eventual_safe_nodes([[1, 3], [2], [1], []]) == [3]


def test_russian_doll_envelopes():
    mod = load("advanced_dp/russian_doll_envelopes.py")
    assert mod.max_envelopes([[5, 4], [6, 4], [6, 7], [2, 3]]) == 3
    assert mod.max_envelopes([[1, 1], [1, 1], [1, 1]]) == 1
    # Edge cases: empty, single, fully nestable chain
    assert mod.max_envelopes([]) == 0
    assert mod.max_envelopes([[3, 3]]) == 1
    assert mod.max_envelopes([[1, 1], [2, 2], [3, 3], [4, 4]]) == 4
    # Equal widths never nest, whatever the heights
    assert mod.max_envelopes([[2, 1], [2, 2], [2, 3]]) == 1
    assert mod.max_envelopes(
        [[4, 5], [4, 6], [6, 7], [2, 3], [1, 1]]) == 4
    # Wider-but-shorter cannot nest inside narrower-but-taller
    assert mod.max_envelopes([[1, 10], [2, 9], [3, 8]]) == 1


def test_minimum_path_sum():
    mod = load("dynamic_programming/minimum_path_sum.py")
    assert mod.min_path_sum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]) == 7
    assert mod.min_path_sum([[1, 2, 3], [4, 5, 6]]) == 12
    # Edge cases: empty, single cell, single row, single column
    assert mod.min_path_sum([]) == 0
    assert mod.min_path_sum([[5]]) == 5
    assert mod.min_path_sum([[1, 2, 3]]) == 6
    assert mod.min_path_sum([[1], [2], [3]]) == 6
    # The cheap route detours around the expensive centre
    assert mod.min_path_sum([[1, 100, 1], [1, 100, 1], [1, 1, 1]]) == 5
    # All zeros: any path sums to zero
    assert mod.min_path_sum([[0, 0], [0, 0]]) == 0


def test_path_with_minimum_effort():
    mod = load("advanced_graphs/path_with_minimum_effort.py")
    assert mod.minimum_effort_path([[1, 2, 2], [3, 8, 2], [5, 3, 5]]) == 2
    assert mod.minimum_effort_path([[1, 2, 3], [3, 8, 4], [5, 3, 5]]) == 1
    assert mod.minimum_effort_path(
        [[1, 2, 1, 1, 1], [1, 2, 1, 2, 1], [1, 2, 1, 2, 1],
         [1, 2, 1, 2, 1], [1, 1, 1, 2, 1]]) == 0
    # Edge cases: empty, single cell, single row, single column
    assert mod.minimum_effort_path([]) == 0
    assert mod.minimum_effort_path([[7]]) == 0
    assert mod.minimum_effort_path([[1, 10, 3]]) == 9
    assert mod.minimum_effort_path([[1], [10], [3]]) == 9
    # A flat detour beats one big climb even though it is longer
    assert mod.minimum_effort_path([[1, 100], [1, 1]]) == 0


def test_design_twitter():
    mod = load("design/design_twitter.py")
    twitter = mod.Twitter()
    twitter.post_tweet(1, 5)
    assert twitter.get_news_feed(1) == [5]
    twitter.follow(1, 2)
    twitter.post_tweet(2, 6)
    assert twitter.get_news_feed(1) == [6, 5]
    twitter.unfollow(1, 2)
    assert twitter.get_news_feed(1) == [5]
    # Edge cases: unknown user, self-follow, duplicate follow
    assert twitter.get_news_feed(99) == []
    twitter.follow(1, 1)
    twitter.follow(1, 2)
    twitter.follow(1, 2)
    assert twitter.get_news_feed(1) == [6, 5]
    # Feed is capped at the 10 most recent, newest first
    for tweet_id in range(100, 115):
        twitter.post_tweet(3, tweet_id)
    assert twitter.get_news_feed(3) == list(range(114, 104, -1))
    # Interleaved authors merge by posting time, not by author
    twitter.follow(1, 3)
    twitter.post_tweet(1, 7)
    assert twitter.get_news_feed(1)[:3] == [7, 114, 113]


def test_regular_expression_matching():
    mod = load("advanced_dp/regular_expression_matching.py")
    assert mod.is_match("aa", "a") is False
    assert mod.is_match("aa", "a*") is True
    assert mod.is_match("ab", ".*") is True
    assert mod.is_match("aab", "c*a*b") is True
    assert mod.is_match("mississippi", "mis*is*p*.") is False
    # Edge cases: empty string/pattern, dot needs a character
    assert mod.is_match("", "") is True
    assert mod.is_match("", "a*") is True
    assert mod.is_match("", "a*b*c*") is True
    assert mod.is_match("", ".") is False
    assert mod.is_match("a", "") is False
    assert mod.is_match("a", ".") is True
    # Star must not let a wrong character through
    assert mod.is_match("ab", "a*b") is True
    assert mod.is_match("ba", "a*b") is False
    assert mod.is_match("aaa", "a*a") is True


def test_binary_tree_vertical_order_traversal():
    mod = load("trees/binary_tree_vertical_order_traversal.py")
    assert mod.vertical_order(mod.build_tree(
        [3, 9, 20, None, None, 15, 7])) == [[9], [3, 15], [20], [7]]
    assert mod.vertical_order(mod.build_tree(
        [3, 9, 8, 4, 0, 1, 7])) == [[4], [9], [3, 0, 1], [8], [7]]
    # Same row and column: left-to-right order is preserved
    assert mod.vertical_order(mod.build_tree(
        [1, 2, 3, 4, 5, 6, 7])) == [[4], [2], [1, 5, 6], [3], [7]]
    # Edge cases: empty, single node, skewed chains
    assert mod.vertical_order(None) == []
    assert mod.vertical_order(mod.build_tree([1])) == [[1]]
    assert mod.vertical_order(mod.build_tree([1, 2, None, 3])) == [[3], [2], [1]]
    assert mod.vertical_order(mod.build_tree([1, None, 2, None, 3])) == [[1], [2], [3]]


def test_trapping_rain_water_ii():
    mod = load("heap/trapping_rain_water_ii.py")
    assert mod.trap_rain_water([
        [1, 4, 3, 1, 3, 2],
        [3, 2, 1, 3, 2, 4],
        [2, 3, 3, 2, 3, 1],
    ]) == 4
    assert mod.trap_rain_water([
        [3, 3, 3, 3, 3],
        [3, 2, 2, 2, 3],
        [3, 2, 1, 2, 3],
        [3, 2, 2, 2, 3],
        [3, 3, 3, 3, 3],
    ]) == 10
    # Edge cases: empty, single cell, single row, flat, no basin
    assert mod.trap_rain_water([]) == 0
    assert mod.trap_rain_water([[5]]) == 0
    assert mod.trap_rain_water([[3, 0, 3]]) == 0
    assert mod.trap_rain_water([[2, 2, 2], [2, 2, 2], [2, 2, 2]]) == 0
    assert mod.trap_rain_water([[1, 1, 1], [1, 0, 1], [1, 1, 1]]) == 1
    # A low gap in the rim drains the basin to the gap's height
    assert mod.trap_rain_water([
        [3, 3, 1, 3, 3],
        [3, 0, 0, 0, 3],
        [3, 3, 3, 3, 3],
    ]) == 3
