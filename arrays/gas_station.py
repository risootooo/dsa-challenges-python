"""
Problem: Gas Station
There are n gas stations on a circular route. Station i provides
gas[i] units; driving from station i to the next station costs
cost[i] units. Starting with an empty tank of unlimited capacity,
return the index of the station to start from so the circuit can be
completed once clockwise, or -1 if no such station exists. If a
solution exists, it is guaranteed to be unique.
Example: gas=[1,2,3,4,5], cost=[3,4,5,1,2] -> 3;
gas=[2,3,4], cost=[3,4,3] -> -1

Approach: If total gas is less than total cost, no start can work.
Otherwise a solution exists: scan once, accumulating the tank from
the current candidate start. Whenever the tank goes negative, every
station from the candidate up to here is ruled out as a start (any
of them would reach this point with no more fuel), so restart the
candidate at the next station with an empty tank. The surviving
candidate is the unique answer.

Time Complexity: O(n)
Space Complexity: O(1)
"""

from __future__ import annotations


def can_complete_circuit(gas: list[int], cost: list[int]) -> int:
    """Return the unique starting station index that completes the
    circuit, or -1 if completing it is impossible."""
    if len(gas) != len(cost) or not gas:
        return -1
    if sum(gas) < sum(cost):
        return -1
    start = 0
    tank = 0
    for i in range(len(gas)):
        tank += gas[i] - cost[i]
        if tank < 0:
            start = i + 1
            tank = 0
    return start


if __name__ == "__main__":
    assert can_complete_circuit([1, 2, 3, 4, 5], [3, 4, 5, 1, 2]) == 3
    assert can_complete_circuit([2, 3, 4], [3, 4, 3]) == -1
    assert can_complete_circuit([5, 1, 2, 3, 4], [4, 4, 1, 5, 1]) == 4
    assert can_complete_circuit([3, 1, 1], [1, 2, 2]) == 0
    # Edge cases: empty input, single station, mismatched lengths
    assert can_complete_circuit([], []) == -1
    assert can_complete_circuit([1], [1]) == 0
    assert can_complete_circuit([1], [2]) == -1
    assert can_complete_circuit([2], [1]) == 0
    assert can_complete_circuit([1, 2], [1]) == -1
    print("gas_station: OK")
