"""
Problem: Asteroid Collision
Given an array asteroids of integers representing asteroids in a
row, the absolute value is each asteroid's size and the sign is
its direction (positive = right, negative = left). All asteroids
move at the same speed. When two collide, the smaller explodes;
if they are the same size, both explode. Asteroids moving in the
same direction never collide. Return the state after all collisions.
Example: [5,10,-5] -> [5,10]; [8,-8] -> []; [10,2,-5] -> [10]

Approach: One pass with a stack of surviving asteroids. A collision
is only possible when the stack top moves right and the incoming
asteroid moves left. Pop smaller right-moving asteroids while the
incoming one survives; if the top is the same size both explode,
and if the top is larger the incoming one explodes. Otherwise the
incoming asteroid joins the survivors on the stack.

Time Complexity: O(n)
Space Complexity: O(n)
"""

from __future__ import annotations


def asteroid_collision(asteroids: list[int]) -> list[int]:
    """Return the asteroids remaining after all collisions."""
    survivors: list[int] = []
    for asteroid in asteroids:
        alive = True
        while alive and asteroid < 0 and survivors and survivors[-1] > 0:
            top = survivors[-1]
            if top < -asteroid:
                survivors.pop()
            elif top == -asteroid:
                survivors.pop()
                alive = False
            else:
                alive = False
        if alive:
            survivors.append(asteroid)
    return survivors


if __name__ == "__main__":
    assert asteroid_collision([5, 10, -5]) == [5, 10]
    assert asteroid_collision([8, -8]) == []
    assert asteroid_collision([10, 2, -5]) == [10]
    # A large left-mover destroys a chain, then meets its match
    assert asteroid_collision([1, 2, 3, -3]) == [1, 2]
    assert asteroid_collision([-2, -1, 1, 2]) == [-2, -1, 1, 2]
    # Same-direction asteroids never collide
    assert asteroid_collision([1, 2, 3]) == [1, 2, 3]
    assert asteroid_collision([-3, -2, -1]) == [-3, -2, -1]
    # Edge cases: empty input, single asteroid
    assert asteroid_collision([]) == []
    assert asteroid_collision([5]) == [5]
    assert asteroid_collision([-5]) == [-5]
    print("asteroid_collision: OK")
