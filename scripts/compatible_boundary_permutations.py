#!/usr/bin/env python3
"""Enumerate endpoint permutations compatible with two pairings.

Positive boundary orientation for a standard oriented rectangle is
counterclockwise. Starting at the upper-left corner, the order is
(T0, B0, B1, T1), not (T0, T1, B1, B0).
"""

from itertools import permutations


# Positive cyclic order: 0=T0, 1=B0, 2=B1, 3=T1.
HORIZONTAL = {frozenset((0, 3)), frozenset((1, 2))}
VERTICAL = {frozenset((0, 1)), frozenset((2, 3))}


def image_matching(permutation):
    return {
        frozenset((permutation[a], permutation[b]))
        for a, b in HORIZONTAL
    }


def main():
    compatible = [
        p for p in permutations(range(4))
        if image_matching(p) == VERTICAL
    ]
    encoded = ["".join(map(str, p)) for p in compatible]
    expected = ["0231", "0321", "1230", "1320",
                "2013", "2103", "3012", "3102"]
    assert encoded == expected
    print("positive cyclic order: T0, B0, B1, T1")
    print("horizontal matching:", sorted(map(sorted, HORIZONTAL)))
    print("vertical matching:", sorted(map(sorted, VERTICAL)))
    print("compatible permutations:", ", ".join(encoded))
    print("count:", len(encoded))


if __name__ == "__main__":
    main()
