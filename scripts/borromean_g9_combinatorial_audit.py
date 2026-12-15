#!/usr/bin/env python3
"""Combinatorial audit for the degree-nine Borromean Magnus problem."""
from itertools import product

ALPHABET = (1, 2, 3)
DEGREE = 9


def is_lyndon(word):
    return all(word < word[i:] + word[:i] for i in range(1, len(word)))


def mobius(n):
    p = 0
    d = 2
    x = n
    while d * d <= x:
        if x % d == 0:
            x //= d
            p += 1
            if x % d == 0:
                return 0
            while x % d == 0:
                x //= d
        d += 1
    if x > 1:
        p += 1
    return -1 if p % 2 else 1


def witt_dimension(rank, degree):
    return sum(
        mobius(d) * rank ** (degree // d)
        for d in range(1, degree + 1)
        if degree % d == 0
    ) // degree


def main():
    words = list(product(ALPHABET, repeat=DEGREE))
    lyndon = [w for w in words if is_lyndon(w)]
    expected = witt_dimension(3, 9)
    per_relator = sum((d + 1) * 3**d for d in range(7))
    total_multipliers = 3 * per_relator
    lower_coordinates = sum(3**d for d in range(9))
    homogeneous_coordinates = 3**9

    assert expected == 2184
    assert len(lyndon) == expected
    assert per_relator == 7108
    assert total_multipliers == 21324
    assert lower_coordinates == 9841
    assert homogeneous_coordinates == 19683

    print("Witt dimension L_9(3):", expected)
    print("Lyndon words enumerated:", len(lyndon))
    print("Bilateral multipliers per relator:", per_relator)
    print("Total bilateral multipliers:", total_multipliers)
    print("Lower-degree coordinates (0..8):", lower_coordinates)
    print("Homogeneous degree-nine coordinates:", homogeneous_coordinates)


if __name__ == "__main__":
    main()
