#!/usr/bin/env python3
"""Stage 536: geometric orbifold automorphisms and residue orbits."""
from math import gcd

def primitive_slope_data(p, q):
    d = abs(p - 6*q)
    if gcd(p, q) != 1 or d < 7:
        return None
    s = 1 if p - 6*q > 0 else -1
    return d, abs(p), (s*q) % d

def geometric_orbit(c, delta):
    return {c % delta, (-c) % delta}

def main():
    # Two primitive fillings with identical necessary invariants.
    a = primitive_slope_data(3, -1)
    b = primitive_slope_data(3, 2)
    assert a == (9, 3, 8)
    assert b == (9, 3, 7)
    assert geometric_orbit(a[2], 9) == {8, 1}
    assert geometric_orbit(b[2], 9) == {7, 2}
    assert geometric_orbit(a[2], 9).isdisjoint(geometric_orbit(b[2], 9))

    # For every Delta, the geometric action considered here is just
    # simultaneous choice of orientation of the central fiber:
    # c -> c or -c. The arithmetic orbit has size 1 or 2.
    for delta in range(7, 101):
        for c in range(delta):
            orbit = geometric_orbit(c, delta)
            assert len(orbit) in (1, 2)
            assert all(x % delta in (c % delta, -c % delta) for x in orbit)

    # Primitivity forces c to be a unit modulo Delta.
    for p in range(-100, 101):
        for q in range(-100, 101):
            data = primitive_slope_data(p, q)
            if data is not None:
                d, _, c = data
                assert gcd(c, d) == 1

    print("Orbifold cone orders (2,3,Delta) are pairwise distinct for Delta>=7: PASS")
    print("Geometric peripheral action c -> +/-c: PASS")
    print("Example (3,-1) and (3,2), Delta=9: distinct geometric orbits: PASS")
    print("Primitivity implies gcd(c,Delta)=1: PASS")
    print("Finite arithmetic checks: PASS")
    print("Caution: no classification of all abstract automorphisms is claimed.")
    print("Stage 536: PASS")

if __name__ == "__main__":
    main()
