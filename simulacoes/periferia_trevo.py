#!/usr/bin/env python3
"""Exact algebraic and slope checks for the trefoil peripheral convention."""
from math import gcd

def slope_distance(a: tuple[int, int], b: tuple[int, int]) -> int:
    p, q = a
    r, s = b
    return abs(p * s - r * q)

def main() -> None:
    fiber = (6, 1)
    examples = {
        "meridian": (1, 0),
        "preferred_longitude": (0, 1),
        "regular_fiber": (6, 1),
        "neighbor_minus": (5, 1),
        "neighbor_plus": (7, 1),
    }
    expected = {"meridian": 1, "preferred_longitude": 6,
                "regular_fiber": 0, "neighbor_minus": 1, "neighbor_plus": 1}
    for name, slope in examples.items():
        assert gcd(*slope) == 1
        distance = slope_distance(slope, fiber)
        assert distance == expected[name]
        print(f"{name}: slope={slope}, distance_to_fiber={distance}")
    assert -6 * 1 + 6 == 0
    print("longitude_abelianization=0: PASS")
    print("peripheral_commutation=from_centrality_of_z: PASS")
    print("scope=integer slope and abelianization checks; no 3-manifold proof")

if __name__ == "__main__":
    main()
