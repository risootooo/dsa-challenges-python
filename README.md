# DSA Challenges — Python

![Python](https://img.shields.io/badge/python-3.10+-blue.svg)
![Tests](https://img.shields.io/badge/tests-180%20passing-brightgreen.svg)
![Problems](https://img.shields.io/badge/problems-180-orange.svg)
![License: MIT](https://img.shields.io/badge/license-MIT-lightgrey.svg)

A practice and portfolio repository of **180 data structures and algorithms
problems solved in clean, typed Python 3**, organised by topic — from
foundations (arrays, hash maps, two pointers) through an **advanced tier**:
system-design data structures (LRU cache), tries, weighted graph algorithms
(Dijkstra, Bellman-Ford, Union-Find, topological sort), two-heap medians,
and advanced dynamic programming.

Each solution is a runnable module — not a platform snippet — with a
docstring stating the problem, the approach, and its time/space
complexity, plus a `__main__` self-check. A pytest suite covers all 180
solutions, and the companion docs distil the reusable patterns:

- 📖 **[Pattern Playbook](docs/PATTERNS.md)** — templates for two pointers,
  sliding window, BFS/DFS, binary search on the answer, DP states,
  Dijkstra, Union-Find, tries, monotonic stacks and heaps, with
  when-to-use guidance.
- 📊 **[Complexity Cheat Sheet](docs/COMPLEXITY.md)** — Big-O tables for the
  core structures and every algorithm in the repo.

> This is a personal practice / portfolio repository built for interview
> preparation and skill development. It is not a record of submissions on
> any coding platform.

## About

I'm Samrat Banerjee — a BCA (Hons) graduate with a finance focus
(equity research, quantitative projects, and an MBA in Financial
Management in progress). This repository is the algorithms side of that
profile: the patterns below — two pointers, sliding window, binary
search, heaps, dynamic programming, graph algorithms — are the same
patterns that show up in screening rounds for analyst, research, and
finance-tech roles.

## Problems — Foundations (1–30)

| # | Problem | Topic | Difficulty | Time | Space |
|---|---------|-------|------------|------|-------|
| 1 | Maximum Subarray | Arrays | Medium | O(n) | O(1) |
| 2 | Product of Array Except Self | Arrays | Medium | O(n) | O(1) extra |
| 3 | Rotate Array | Arrays | Medium | O(n) | O(1) |
| 4 | Best Time to Buy and Sell Stock | Arrays | Easy | O(n) | O(1) |
| 5 | Valid Anagram | Strings | Easy | O(n) | O(k) |
| 6 | Longest Common Prefix | Strings | Easy | O(n·m) | O(1) extra |
| 7 | Reverse Words in a String | Strings | Medium | O(n) | O(n) |
| 8 | Two Sum | Hash Maps | Easy | O(n) | O(n) |
| 9 | Group Anagrams | Hash Maps | Medium | O(n·k log k) | O(n·k) |
| 10 | Valid Palindrome | Two Pointers | Easy | O(n) | O(1) |
| 11 | Container With Most Water | Two Pointers | Medium | O(n) | O(1) |
| 12 | 3Sum | Two Pointers | Medium | O(n²) | O(1) extra |
| 13 | Longest Substring Without Repeating Characters | Sliding Window | Medium | O(n) | O(min(n, Σ)) |
| 14 | Minimum Window Substring | Sliding Window | Hard | O(\|s\|+\|t\|) | O(\|t\|) |
| 15 | Binary Search | Binary Search | Easy | O(log n) | O(1) |
| 16 | Search in Rotated Sorted Array | Binary Search | Medium | O(log n) | O(1) |
| 17 | Valid Parentheses | Stack | Easy | O(n) | O(n) |
| 18 | Daily Temperatures | Stack | Medium | O(n) | O(n) |
| 19 | Reverse Linked List | Linked List | Easy | O(n) | O(1) |
| 20 | Merge Two Sorted Lists | Linked List | Easy | O(n+m) | O(1) extra |
| 21 | Maximum Depth of Binary Tree | Trees | Easy | O(n) | O(h) |
| 22 | Invert Binary Tree | Trees | Easy | O(n) | O(h) |
| 23 | Binary Tree Level Order Traversal | Trees | Medium | O(n) | O(n) |
| 24 | Number of Islands | Graphs | Medium | O(rows·cols) | O(rows·cols) |
| 25 | Flood Fill | Graphs | Easy | O(rows·cols) | O(rows·cols) |
| 26 | Kth Largest Element in an Array | Heap | Medium | O(n log k) | O(k) |
| 27 | Top K Frequent Elements | Heap / Bucket | Medium | O(n) | O(n) |
| 28 | Climbing Stairs | Dynamic Programming | Easy | O(n) | O(1) |
| 29 | Coin Change | Dynamic Programming | Medium | O(amount·coins) | O(amount) |
| 30 | House Robber | Dynamic Programming | Medium | O(n) | O(1) |

## Problems — Advanced (31–180)

The advanced tier targets the patterns that separate screening rounds from
final rounds: designing data structures under strict complexity budgets,
weighted graph algorithms, and DP where the state definition is the problem.

| # | Problem | Topic | Difficulty | Time | Space |
|---|---------|-------|------------|------|-------|
| 31 | LRU Cache | Design | Medium | O(1) get/put | O(capacity) |
| 32 | Min Stack | Design | Medium | O(1) all ops | O(n) |
| 33 | Implement Trie (Prefix Tree) | Tries | Medium | O(L) per op | O(total chars) |
| 34 | Word Search II | Tries | Hard | O(m·n·4^L) worst | O(total chars) |
| 35 | Dijkstra's Shortest Path | Advanced Graphs | Medium | O((V+E) log V) | O(V+E) |
| 36 | Network Delay Time | Advanced Graphs | Medium | O((V+E) log V) | O(V+E) |
| 37 | Course Schedule (Topological Sort) | Advanced Graphs | Medium | O(V+E) | O(V+E) |
| 38 | Redundant Connection (Union-Find) | Advanced Graphs | Medium | O(n·α(n)) | O(n) |
| 39 | Cheapest Flights Within K Stops (Bellman-Ford) | Advanced Graphs | Medium | O(k·E) | O(V) |
| 40 | Find Median from Data Stream (Two Heaps) | Heap | Hard | O(log n) add, O(1) median | O(n) |
| 41 | Merge K Sorted Lists | Heap | Hard | O(N log k) | O(k) |
| 42 | Sliding Window Maximum (Monotonic Deque) | Sliding Window | Hard | O(n) | O(k) |
| 43 | Longest Increasing Subsequence | Advanced DP | Medium | O(n log n) | O(n) |
| 44 | Edit Distance | Advanced DP | Medium | O(m·n) | O(n) |
| 45 | 0/1 Knapsack | Advanced DP | Medium | O(n·capacity) | O(capacity) |
| 46 | Word Break | Advanced DP | Medium | O(n·L) | O(n) |
| 47 | KMP Pattern Search | Strings | Hard | O(n+m) | O(m) |
| 48 | Longest Palindromic Substring | Strings | Medium | O(n²) | O(1) extra |
| 49 | Serialize and Deserialize Binary Tree | Trees | Hard | O(n) | O(n) |
| 50 | Binary Tree Maximum Path Sum | Trees | Hard | O(n) | O(h) |
| 51 | Clone Graph | Graphs | Medium | O(V+E) | O(V) |
| 52 | Longest Common Subsequence | Dynamic Programming | Medium | O(m·n) | O(min(m,n)) |
| 53 | Validate Binary Search Tree | Trees | Medium | O(n) | O(h) |
| 54 | Search a 2D Matrix | Binary Search | Medium | O(log(m·n)) | O(1) |
| 55 | Rotting Oranges | Graphs | Medium | O(rows·cols) | O(rows·cols) |
| 56 | Decode Ways | Dynamic Programming | Medium | O(n) | O(1) |
| 57 | Course Schedule II | Advanced Graphs | Medium | O(V+E) | O(V+E) |
| 58 | Binary Tree Right Side View | Trees | Medium | O(n) | O(n) |
| 59 | Pacific Atlantic Water Flow | Graphs | Medium | O(rows·cols) | O(rows·cols) |
| 60 | Lowest Common Ancestor of a Binary Tree | Trees | Medium | O(n) | O(h) |
| 61 | Merge Intervals | Intervals | Medium | O(n log n) | O(n) |
| 62 | Combination Sum | Backtracking | Medium | O(N^(T/M)) | O(T/M) |
| 63 | Insert Interval | Intervals | Medium | O(n) | O(n) |
| 64 | Permutations | Backtracking | Medium | O(n·n!) | O(n) |
| 65 | Word Search | Backtracking | Medium | O(m·n·4^L) worst | O(L) |
| 66 | Kth Smallest Element in a BST | Trees | Medium | O(h+k) | O(h) |
| 67 | Time Based Key-Value Store | Design | Medium | O(log n) get | O(total sets) |
| 68 | Task Scheduler | Heap | Medium | O(T log k) | O(k) |
| 69 | Rotate Image | Arrays | Medium | O(n²) | O(1) extra |
| 70 | Meeting Rooms | Intervals | Easy | O(n log n) | O(n) |
| 71 | Spiral Matrix | Arrays | Medium | O(m·n) | O(1) extra |
| 72 | Set Matrix Zeroes | Arrays | Medium | O(m·n) | O(1) extra |
| 73 | Subsets | Backtracking | Medium | O(n·2^n) | O(n) |
| 74 | Partition Equal Subset Sum | Advanced DP | Medium | O(n·target) | O(target) |
| 75 | Generate Parentheses | Backtracking | Medium | O(4^n / sqrt(n)) | O(n) |
| 76 | Koko Eating Bananas | Binary Search | Medium | O(n·log(max)) | O(1) |
| 77 | Non-overlapping Intervals | Intervals | Medium | O(n log n) | O(n) |
| 78 | Longest Repeating Character Replacement | Sliding Window | Medium | O(n) | O(1) extra |
| 79 | Diameter of Binary Tree | Trees | Easy | O(n) | O(h) |
| 80 | Unique Paths | Dynamic Programming | Medium | O(m·n) | O(n) |
| 81 | Longest Consecutive Sequence | Hash Maps | Medium | O(n) | O(n) |
| 82 | Find Minimum in Rotated Sorted Array | Binary Search | Medium | O(log n) | O(1) |
| 83 | Word Ladder | Graphs | Hard | O(N·L²) | O(N·L) |
| 84 | N-Queens | Backtracking | Hard | O(n!) | O(n) |
| 85 | Trapping Rain Water | Two Pointers | Hard | O(n) | O(1) |
| 86 | Largest Rectangle in Histogram | Stack | Hard | O(n) | O(n) |
| 87 | Palindromic Substrings | Dynamic Programming | Medium | O(n²) | O(1) extra |
| 88 | Surrounded Regions | Graphs | Medium | O(rows·cols) | O(rows·cols) |
| 89 | Evaluate Reverse Polish Notation | Stack | Medium | O(n) | O(n) |
| 90 | Meeting Rooms II | Intervals | Medium | O(n log n) | O(n) |
| 91 | Binary Tree Zigzag Level Order Traversal | Trees | Medium | O(n) | O(n) |
| 92 | Design Add and Search Words Data Structure | Tries | Medium | O(L) add, O(26^d · L) search worst | O(total chars) |
| 93 | Jump Game | Dynamic Programming | Medium | O(n) | O(1) |
| 94 | Letter Combinations of a Phone Number | Backtracking | Medium | O(4^n · n) | O(n) |
| 95 | Construct Binary Tree from Preorder and Inorder Traversal | Trees | Medium | O(n) | O(n) |
| 96 | Find Peak Element | Binary Search | Medium | O(log n) | O(1) |
| 97 | K Closest Points to Origin | Heap | Medium | O(n log k) | O(k) |
| 98 | Permutation in String | Sliding Window | Medium | O(n) | O(k) |
| 99 | Subtree of Another Tree | Trees | Easy | O(n · m) | O(h) |
| 100 | Target Sum | Dynamic Programming | Medium | O(n · total) | O(total) |
| 101 | House Robber II | Dynamic Programming | Medium | O(n) | O(1) |
| 102 | Gas Station | Arrays | Medium | O(n) | O(1) |
| 103 | Reorder List | Linked List | Medium | O(n) | O(1) |
| 104 | Accounts Merge | Graphs | Medium | O(E log E) | O(E) |
| 105 | Combination Sum II | Backtracking | Medium | O(2^n) | O(n) |
| 106 | Copy List with Random Pointer | Linked List | Medium | O(n) | O(n) |
| 107 | Number of Provinces | Graphs | Medium | O(n²) | O(n) |
| 108 | Maximum Product Subarray | Dynamic Programming | Medium | O(n) | O(1) |
| 109 | Jump Game II | Dynamic Programming | Medium | O(n) | O(1) |
| 110 | Asteroid Collision | Stack | Medium | O(n) | O(n) |
| 111 | Balanced Binary Tree | Trees | Easy | O(n) | O(h) |
| 112 | Kth Largest Element in a Stream | Design | Medium | O(log k) per add | O(k) |
| 113 | Remove Nth Node From End of List | Linked List | Medium | O(n) | O(1) |
| 114 | Interleaving String | Advanced DP | Medium | O(m·n) | O(n) |
| 115 | 01 Matrix | Graphs | Medium | O(rows·cols) | O(rows·cols) |
| 116 | Partition Labels | Strings | Medium | O(n) | O(1) extra |
| 117 | Find All Anagrams in a String | Sliding Window | Medium | O(n) | O(k) |
| 118 | Longest Palindromic Subsequence | Dynamic Programming | Medium | O(n²) | O(n) |
| 119 | Last Stone Weight | Heap | Easy | O(n log n) | O(n) |
| 120 | Decode String | Stack | Medium | O(output) | O(output) |
| 121 | Search a 2D Matrix II | Binary Search | Medium | O(m + n) | O(1) |
| 122 | Car Fleet | Stack | Medium | O(n log n) | O(n) |
| 123 | Graph Valid Tree | Graphs | Medium | O(n·α(n)) | O(n) |
| 124 | Count Good Nodes in Binary Tree | Trees | Medium | O(n) | O(h) |
| 125 | Palindrome Partitioning | Backtracking | Medium | O(n·2^n) | O(n) |
| 126 | Median of Two Sorted Arrays | Binary Search | Hard | O(log(min(m, n))) | O(1) |
| 127 | Minimum Height Trees | Graphs | Medium | O(n) | O(n) |
| 128 | Kth Smallest Element in a Sorted Matrix | Heap | Medium | O((n + k) log n) | O(n) |
| 129 | Sort Colors | Two Pointers | Medium | O(n) | O(1) |
| 130 | Combination Sum IV | Dynamic Programming | Medium | O(target·n) | O(target) |
| 131 | Alien Dictionary | Graphs | Hard | O(total chars) | O(total chars) |
| 132 | LFU Cache | Design | Hard | O(1) get/put | O(capacity) |
| 133 | Swim in Rising Water | Advanced Graphs | Hard | O(n² log n) | O(n²) |
| 134 | Longest Increasing Path in a Matrix | Dynamic Programming | Hard | O(m·n) | O(m·n) |
| 135 | Find First and Last Position of Element in Sorted Array | Binary Search | Medium | O(log n) | O(1) |
| 136 | House Robber III | Trees | Medium | O(n) | O(h) |
| 137 | Reconstruct Itinerary | Advanced Graphs | Hard | O(E log E) | O(E) |
| 138 | Reverse Nodes in k-Group | Linked List | Hard | O(n) | O(1) |
| 139 | Is Graph Bipartite? | Graphs | Medium | O(V + E) | O(V) |
| 140 | Coin Change II | Dynamic Programming | Medium | O(amount·coins) | O(amount) |
| 141 | Min Cost to Connect All Points | Advanced Graphs | Medium | O(n² log n) | O(n²) |
| 142 | Subarray Sum Equals K | Hash Maps | Medium | O(n) | O(n) |
| 143 | Walls and Gates | Graphs | Medium | O(rows·cols) | O(rows·cols) |
| 144 | Maximal Square | Dynamic Programming | Medium | O(rows·cols) | O(cols) |
| 145 | Flatten Binary Tree to Linked List | Trees | Medium | O(n) | O(1) extra |
| 146 | Top K Frequent Words | Heap | Medium | O(n log k) | O(n) |
| 147 | Binary Tree Paths | Trees | Easy | O(n·h) | O(h) |
| 148 | Minimum Size Subarray Sum | Sliding Window | Medium | O(n) | O(1) |
| 149 | Evaluate Division | Graphs | Medium | O(Q·(V+E)) | O(V+E) |
| 150 | Best Time to Buy and Sell Stock with Cooldown | Dynamic Programming | Medium | O(n) | O(1) |
| 151 | Path Sum III | Trees | Medium | O(n) | O(h) |
| 152 | Find K Pairs with Smallest Sums | Heap | Medium | O(k log k) | O(k) |
| 153 | Max Consecutive Ones III | Sliding Window | Medium | O(n) | O(1) |
| 154 | Capacity To Ship Packages Within D Days | Binary Search | Medium | O(n log sum) | O(1) |
| 155 | Insert Delete GetRandom O(1) | Design | Medium | O(1) avg | O(n) |
| 156 | Minimum Number of Arrows to Burst Balloons | Intervals | Medium | O(n log n) | O(n) |
| 157 | Subsets II | Backtracking | Medium | O(n·2^n) | O(n) |
| 158 | Add Two Numbers | Linked List | Medium | O(max(m,n)) | O(max(m,n)) |
| 159 | Basic Calculator II | Stack | Medium | O(n) | O(n) |
| 160 | Replace Words | Tries | Medium | O(total chars) | O(total root chars) |
| 161 | Longest Valid Parentheses | Stack | Hard | O(n) | O(n) |
| 162 | Rotate List | Linked List | Medium | O(n) | O(1) extra |
| 163 | Maximum XOR of Two Numbers in an Array | Tries | Medium | O(n·B) | O(n·B) |
| 164 | Reorganize String | Heap | Medium | O(n log k) | O(k) |
| 165 | Unique Paths II | Dynamic Programming | Medium | O(m·n) | O(n) |
| 166 | Find the Duplicate Number | Two Pointers | Medium | O(n) | O(1) |
| 167 | Burst Balloons | Advanced DP | Hard | O(n³) | O(n²) |
| 168 | Shortest Path in Binary Matrix | Graphs | Medium | O(n²) | O(n²) |
| 169 | Maximum Frequency Stack | Design | Hard | O(1) per op | O(n) |
| 170 | Open the Lock | Graphs | Medium | O(10⁴) | O(10⁴) |
| 171 | Snakes and Ladders | Graphs | Medium | O(n²) | O(n²) |
| 172 | Binary Tree Cameras | Trees | Hard | O(n) | O(h) |
| 173 | Find Eventual Safe States | Graphs | Medium | O(V+E) | O(V+E) |
| 174 | Russian Doll Envelopes | Advanced DP | Hard | O(n log n) | O(n) |
| 175 | Minimum Path Sum | Dynamic Programming | Medium | O(m·n) | O(n) |
| 176 | Path With Minimum Effort | Advanced Graphs | Medium | O(m·n log(m·n)) | O(m·n) |
| 177 | Design Twitter | Design | Medium | O((10+f) log f) feed | O(tweets+follows) |
| 178 | Regular Expression Matching | Advanced DP | Hard | O(\|s\|·\|p\|) | O(\|s\|·\|p\|) |
| 179 | Binary Tree Vertical Order Traversal | Trees | Medium | O(n) | O(n) |
| 180 | Trapping Rain Water II | Heap | Hard | O(m·n log(m·n)) | O(m·n) |

Difficulty is the commonly used Easy / Medium / Hard grading for these
well-known problem patterns.

## Repository structure

```
dsa-challenges-python/
├── arrays/               # Kadane's, prefix/suffix products, rotation, stock profit, rotate image (transpose + reverse), spiral order, set matrix zeroes, gas station (greedy restart)
├── strings/              # anagrams, prefixes, KMP search, palindromic substrings, partition labels (last-occurrence greedy)
├── hashmaps/             # two sum, grouping by canonical key, longest consecutive sequence (hash-set starts), subarray sum equals k (prefix-sum frequencies)
├── two_pointers/         # palindrome, container, 3Sum, trapping rain water (two-pointer bounds), sort colors (Dutch national flag)
├── sliding_window/       # longest/minimum window, monotonic-deque maximum, character replacement (feasible-window check), permutation in string (fixed-window counts), find all anagrams (fixed-window counts), minimum size subarray sum (expand/shrink monotonic window), max consecutive ones III (at-most-k-zeros window)
├── binary_search/        # classic, rotated array, 2D matrix, binary search on the answer (Koko), minimum in rotated array, peak element (binary search on the slope), 2D matrix II (staircase search), median of two sorted arrays (partition binary search), first/last position (left/right-biased binary search), capacity to ship packages (binary search on the answer)
├── stack/                # parentheses, monotonic stack, largest rectangle in histogram, reverse polish notation (operand stack), asteroid collision (survivor stack), decode string (count + string stacks), car fleet (fleet arrival-time stack), basic calculator II (signed-term stack), longest valid parentheses (sentinel-base index stack)
├── linked_list/          # reversal, merging, reorder list (split + reverse + interleave), copy list with random pointer (hash map original -> copy), remove nth from end (gap two pointers), reverse nodes in k-group (probe + in-place group reversal), add two numbers (digit carry walk), rotate list (ring close + break) (with ListNode helpers)
├── trees/                # depth, inversion, BFS order, serialization, max path sum, BST validation, LCA, kth smallest in BST, diameter, zigzag level order, rebuild from preorder + inorder traversals, subtree of another tree (same-tree match at every node), balanced binary tree (bottom-up height sentinel), count good nodes (root-path maximum DFS), house robber III (rob/skip pair tree DP), flatten binary tree (Morris-style predecessor splice), binary tree paths (root-to-leaf DFS backtracking), path sum III (root-path prefix-sum frequencies), binary tree cameras (greedy three-state post-order), vertical order traversal (column-tagged BFS)
├── graphs/               # island counting, flood fill (grid DFS), rotting oranges (BFS), pacific-atlantic, word ladder (wildcard-pattern BFS), surrounded regions (border DFS), accounts merge (union-find over shared emails), number of provinces (connected components DFS), 01 matrix (multi-source BFS), graph valid tree (union-find cycle check), minimum height trees (leaf peeling to the centre), alien dictionary (adjacent-pair precedence + Kahn topological sort), is graph bipartite (BFS 2-colouring), evaluate division (weighted-ratio DFS), shortest path in binary matrix (8-directional BFS), open the lock (state-space BFS), snakes and ladders (board BFS, boustrophedon mapping)
├── heap/                 # kth largest, top-k, merge K lists, two-heap median, task scheduler, k closest points (bounded max-heap), last stone weight (negated max-heap smashing), kth smallest in a sorted matrix (row-merge min-heap), top k frequent words (bounded heap, reversed-string tie-break), find k pairs with smallest sums (row-merge min-heap), reorganize string (most-frequent-available greedy), trapping rain water II (boundary min-heap expansion)
├── dynamic_programming/  # stairs, coin change, house robber, house robber II (circular: two linear passes), LCS, decode ways, unique paths (grid DP), palindromic substrings (expand around centre), jump game (greedy furthest-reach), jump game II (greedy level expansion), target sum (reachable-sums DP), maximum product subarray (max/min running product), longest palindromic subsequence (interval DP, rolling rows), combination sum IV (order-sensitive sequence counting), longest increasing path in a matrix (memoised DFS on the increasing-value DAG), coin change II (coins-outer unbounded-knapsack counting), stock with cooldown (three-state DP), minimum path sum (rolling-row grid DP)
├── design/               # LRU cache (hash map + doubly linked list), min stack, time-based key-value store, kth largest in a stream (bounded min-heap), LFU cache (frequency buckets + min-frequency pointer), insert/delete/getRandom O(1) (list + index map swap-remove)
├── tries/                # trie implementation, word search II, word dictionary (wildcard '.' search), replace words (shortest-root trie walk), maximum XOR of two numbers (binary trie, opposite-bit walk)
├── advanced_graphs/      # Dijkstra, Bellman-Ford, Kahn topo sort, union-find, swim in rising water (minimax Dijkstra), reconstruct itinerary (Hierholzer Eulerian trail), min cost to connect all points (Prim MST), path with minimum effort (minimax Dijkstra)
├── advanced_dp/          # LIS O(n log n), edit distance, knapsack, word break, partition equal subset sum (subset-sum DP), interleaving string (rolling-row DP), burst balloons (interval DP, burst-last)
├── intervals/            # merge intervals (sort + sweep), insert interval (three-phase sweep), meeting rooms (adjacent overlap check), non-overlapping intervals (greedy by earliest end), meeting rooms II (min-heap of end times), minimum arrows to burst balloons (greedy by earliest end)
├── backtracking/         # combination sum (DFS with pruning), combination sum II (same-level duplicate skip), permutations (used-flag DFS), word search (grid DFS), subsets (start-index DFS), generate parentheses (open/close-count DFS), N-Queens (attack-set pruning), letter combinations (keypad DFS), palindrome partitioning (palindromic-piece DFS), subsets II (same-level duplicate skip)
├── docs/
│   ├── PATTERNS.md       # reusable pattern templates + when to use each
│   └── COMPLEXITY.md     # Big-O cheat sheet for structures & algorithms here
└── tests/
    ├── test_solutions.py # pytest suite: problems 1–180 (foundations + later additions)
    └── test_advanced.py  # pytest suite: problems 31–50
```

## Run the tests

Requires Python 3.10+.

```bash
pip install -r requirements.txt
python -m pytest -q
```

Run any single solution directly, e.g.:

```bash
python arrays/max_subarray.py
python design/lru_cache.py
python advanced_graphs/dijkstra.py
```

## Learning roadmap

How this set was built, and a sensible order to study it in:

1. **Foundations** — Arrays, Strings, Hash Maps (Two Sum → Group Anagrams)
2. **Pointer patterns** — Two Pointers, then Sliding Window
3. **Log-time search** — Binary Search, including the rotated-array variant
4. **Linear structures** — Stack (incl. monotonic stack), Linked List
5. **Hierarchies & grids** — Trees (DFS + BFS), Graphs (grid DFS)
6. **Selection problems** — Heap / top-k patterns
7. **Optimisation** — Dynamic Programming (1-D DP first: stairs, robber, coins)
8. **Design** — LRU Cache and Min Stack: data structures under O(1) budgets
9. **String algorithms** — Trie, KMP, expand-around-centre palindromes
10. **Weighted graphs** — Dijkstra, Bellman-Ford, Union-Find, topological sort
11. **Advanced DP** — state design: LIS, edit distance, knapsack, word break

**Next steps I plan to add:** more interval problems,
segment tree / BIT, and timed re-solves of the Hard problems above.

## Notes on style

- Type hints on every function; `from __future__ import annotations`.
- No platform-specific `Solution` class wrappers — plain functions and
  small classes that can be imported, tested, and reused.
- Linked-list and tree solutions include small node definitions and
  builder helpers so they run standalone.
- Advanced solutions state *why* the algorithm works (invariants, pruning,
  ordering tricks), not just what it does — see the knapsack descending-loop
  and bounded Bellman-Ford notes.

## License

MIT — see [LICENSE](LICENSE) if present, otherwise treat code in this
repository as available for learning and reference with attribution.
