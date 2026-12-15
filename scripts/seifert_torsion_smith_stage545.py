#!/usr/bin/env python3
"""Stage 545: exact Smith coordinates for the Delta=9 surgery extensions."""
from math import gcd
from sympy import Matrix

A = Matrix([[1, 1, 1], [2, 0, 0], [0, 3, 0], [0, 0, 9]])
U = Matrix([
    [1, 0, 0, 0],
    [-2, 1, 1, 0],
    [-6, 3, 2, 1],
    [-18, 9, 6, 2],
])


def smith_coordinates(vector):
    image = U * Matrix(vector)
    return int(image[2]) % 3, int(image[3])


def main():
    assert abs(int(U.det())) == 1
    UA = U * A
    # The image lattice in these coordinates has first two coordinates
    # unrestricted, third coordinate exactly 3Z, and fourth coordinate 0.
    assert [int(UA[2, j]) for j in range(3)] == [0, 0, 3]
    assert all(int(UA[3, j]) == 0 for j in range(3))
    assert gcd(*(int(UA[i, j]) for j in range(3) for i in (0, 1))) == 1

    # Primitive slopes with the same Delta=9 and p=3.
    first = (3, -1, 1)   # (p,q,s)
    second = (3, 2, -1)
    for p, q, s in (first, second):
        assert p - 6*q == s*9
        assert gcd(p, q) == 1

    e1 = (0, 1, -1, first[2]*first[1])
    e2 = (0, 1, -1, second[2]*second[1])
    c1, n1 = smith_coordinates(e1)
    c2, n2 = smith_coordinates(e2)

    assert (c1, n1) == (0, 1)
    assert (c2, n2) == (2, -1)
    orbit1 = {(c1, n1), ((-c1) % 3, -n1)}
    orbit2 = {(c2, n2), ((-c2) % 3, -n2)}
    assert orbit1.isdisjoint(orbit2)

    # Reflection and fiber inversion each act by simultaneous sign;
    # the two orbits remain disjoint.
    print("Unimodular Smith-coordinate change: PASS")
    print("Cokernel is Z x C3 for Delta=9: PASS")
    print("Slope (3,-1): torsion=0, free=+1: PASS")
    print("Slope (3,2): torsion=2, free=-1: PASS")
    print("Sign orbits are disjoint: PASS")
    print("Stage 545: PASS")


if __name__ == "__main__":
    main()
