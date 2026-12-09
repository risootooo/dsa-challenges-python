"""
Problem: Car Fleet
There are n cars at given positions and speeds on a one-lane road, all
going toward the same target. A car cannot pass another car ahead of
it, so a faster car that catches a slower one joins its fleet and
drives at the slower car's speed. Return the number of car fleets
that arrive at the target.
Example: target=12, position=[10,8,0,5,3], speed=[2,4,1,1,3] -> 3;
         target=10, position=[3], speed=[3] -> 1;
         target=100, position=[0,2,4], speed=[4,2,1] -> 1

Approach: Sort the cars by starting position, closest to the target
first, and compute each car's arrival time if it drove alone. Walk in
that order keeping the slowest (largest) arrival time seen so far: a
car whose own time is larger than every car ahead of it can never
catch them, so it starts a new fleet; otherwise it is absorbed into
the fleet ahead. The stack of fleet arrival times makes this explicit.

Time Complexity: O(n log n)
Space Complexity: O(n)
"""

from __future__ import annotations


def car_fleet(target: int, position: list[int], speed: list[int]) -> int:
    """Return the number of fleets that reach ``target``."""
    cars = sorted(zip(position, speed), reverse=True)
    fleet_times: list[float] = []
    for pos, spd in cars:
        arrival = (target - pos) / spd
        if not fleet_times or arrival > fleet_times[-1]:
            fleet_times.append(arrival)
    return len(fleet_times)


if __name__ == "__main__":
    assert car_fleet(12, [10, 8, 0, 5, 3], [2, 4, 1, 1, 3]) == 3
    assert car_fleet(10, [3], [3]) == 1
    assert car_fleet(100, [0, 2, 4], [4, 2, 1]) == 1
    assert car_fleet(10, [0, 5], [1, 1]) == 2
    assert car_fleet(10, [0, 5], [2, 1]) == 1
    # Edge cases: no cars, single car, identical cars, already at target speed order
    assert car_fleet(12, [], []) == 0
    assert car_fleet(12, [11], [1]) == 1
    assert car_fleet(12, [0, 0], [1, 1]) == 1
    assert car_fleet(12, [0, 6], [1, 2]) == 2
    print("car_fleet: OK")
