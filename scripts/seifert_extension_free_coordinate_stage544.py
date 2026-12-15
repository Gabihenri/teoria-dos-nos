#!/usr/bin/env python3
"""Stage 544: primitive integral free coordinate on H^2.

For L=lcm(6,Delta), lambda(d,a,b,c)=L*d-(L/2)*a-(L/3)*b-(L/Delta)*c
annihilates the lift-change lattice and is primitive. On the surgery
class (0,1,-1,s*q), it equals -s*L*p/(6*Delta), where
p-6q=s*Delta. This is an integral necessary invariant, up to sign.
"""
from math import gcd, lcm


def free_coordinate(delta, vector):
    L = lcm(6, delta)
    d, a, b, c = vector
    return L*d - (L//2)*a - (L//3)*b - (L//delta)*c


def verify_columns(delta):
    L = lcm(6, delta)
    cols = ((1, 2, 0, 0), (1, 0, 3, 0), (1, 0, 0, delta))
    for d, a, b, c in cols:
        assert free_coordinate(delta, (d, a, b, c)) == 0
    coeffs = (L, L//2, L//3, L//delta)
    assert gcd(*coeffs) == 1


def verify_slopes(delta):
    for q in range(-80, 81):
        for s in (-1, 1):
            p = 6*q + s*delta
            if gcd(p, q) != 1:
                continue
            e = (0, 1, -1, s*q)
            value = free_coordinate(delta, e)
            expected = -s * lcm(6, delta) * p // (6*delta)
            assert value == expected
            assert (6*delta) * value == -s*lcm(6, delta)*p


def main():
    for delta in range(6, 101):
        verify_columns(delta)
        verify_slopes(delta)

    # Euclidean signature: Delta=6, primitive slopes have 6|p.
    for q in range(-80, 81):
        for s in (-1, 1):
            p = 6*q + 6*s
            if gcd(p, q) == 1:
                assert p % 6 == 0
                assert free_coordinate(6, (0, 1, -1, s*q)) == -s*p//6

    print("Integral primitive free homomorphism: PASS")
    print("Annihilation of all lift-change columns: PASS")
    print("Surgery free-coordinate identity Delta=6..100: PASS")
    print("Euclidean case free coordinate = -s*p/6: PASS")
    print("Stage 544: PASS")


if __name__ == "__main__":
    main()
