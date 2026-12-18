"""
Problem: Reconstruct Itinerary
Given a list of airline tickets [from, to], reconstruct the itinerary
starting at "JFK" that uses every ticket exactly once. If several valid
itineraries exist, return the lexicographically smallest one.
Example: [["MUC","LHR"],["JFK","MUC"],["SFO","SJC"],["LHR","SFO"]]
         -> ["JFK","MUC","LHR","SFO","SJC"]

Approach: This is an Eulerian path in a directed multigraph. Sort each
airport's destinations in reverse so the smallest is popped first, then
run Hierholzer's algorithm iteratively: walk consuming tickets until
stuck, record that airport as finished, and backtrack. Reversing the
finished order yields the lexicographically smallest Eulerian trail.
Assumes a valid itinerary exists (as the problem guarantees); returns
[] for no tickets.

Time Complexity: O(E log E) for sorting adjacency lists
Space Complexity: O(E)
"""

from __future__ import annotations

from collections import defaultdict


def find_itinerary(tickets: list[list[str]]) -> list[str]:
    """Return the lexicographically smallest itinerary using all tickets."""
    if not tickets:
        return []
    graph: dict[str, list[str]] = defaultdict(list)
    for src, dst in tickets:
        graph[src].append(dst)
    for destinations in graph.values():
        destinations.sort(reverse=True)

    route: list[str] = []
    stack = ["JFK"]
    while stack:
        while graph[stack[-1]]:
            stack.append(graph[stack[-1]].pop())
        route.append(stack.pop())
    route.reverse()
    # No valid trail using every ticket (disconnected tickets).
    if len(route) != len(tickets) + 1:
        return []
    return route


if __name__ == "__main__":
    assert find_itinerary([["MUC", "LHR"], ["JFK", "MUC"], ["SFO", "SJC"], ["LHR", "SFO"]]) == ["JFK", "MUC", "LHR", "SFO", "SJC"]
    assert find_itinerary([["JFK", "SFO"], ["JFK", "ATL"], ["SFO", "ATL"], ["ATL", "JFK"], ["ATL", "SFO"]]) == ["JFK", "ATL", "JFK", "SFO", "ATL", "SFO"]
    assert find_itinerary([]) == []
    assert find_itinerary([["JFK", "AAA"]]) == ["JFK", "AAA"]
    print("reconstruct_itinerary: OK")
