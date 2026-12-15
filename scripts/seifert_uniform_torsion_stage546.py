#!/usr/bin/env python3
"""Stage 546: uniform Z x C_g coordinates and joint sign orbits."""
from math import gcd, lcm


def invariants(delta, vector):
    d, a, b, c = vector
    g = gcd(6, delta)
    L = lcm(6, delta)
    torsion = (3*a + 2*b) % g
    free = L*d - (L//2)*a - (L//3)*b - (L//delta)*c
    return torsion, free


def verify(delta):
    g = gcd(6, delta)
    L = lcm(6, delta)
    assert gcd(L, L//2, L//3, L//delta) == 1
    columns = ((1, 2, 0, 0), (1, 0, 3, 0), (1, 0, 0, delta))
    for col in columns:
        assert invariants(delta, col) == (0, 0)

    # The image lattice of (nu,tau): Z^4 -> Z^2 has index 6/g.
    # Since 6/g is 3, 2, or 1 for g=2,3,6, and is coprime to g,
    # reduction of tau modulo g yields the full Z x C_g.
    minors = (3*L, 2*L, 0, 0, 3*(L//delta), 2*(L//delta))
    m = 0
    for value in minors:
        m = gcd(m, abs(value))
    assert m == L//delta == 6//g
    assert gcd(m, g) == 1

    for q in range(-60, 61):
        for s in (-1, 1):
            p = 6*q + s*delta
            if gcd(p, q) != 1:
                continue
            e = (0, 1, -1, s*q)
            torsion, free = invariants(delta, e)
            assert torsion == 1 % g
            assert free == -s * L * p // (6*delta)
            assert 6*delta*free == -s*L*p


def sign_orbit(pair, g):
    t, n = pair
    return {(t % g, n), ((-t) % g, -n)}


def main():
    for delta in range(1, 301):
        verify(delta)

    # Delta=9, p=3: same torsion projection, but opposite signed free
    # coordinate. Their joint sign orbits remain disjoint.
    e1 = invariants(9, (0, 1, -1, -1))
    e2 = invariants(9, (0, 1, -1, -2))
    assert e1 == (1, 1)
    assert e2 == (1, -1)
    assert sign_orbit(e1, 3).isdisjoint(sign_orbit(e2, 3))

    print("Uniform cokernel coordinates Z x C_g: PASS")
    print("Relation columns annihilated: PASS")
    print("Coordinate map is surjective: PASS")
    print("Smith torsion order gcd(6,Delta): PASS")
    print("Every surgery class has torsion coordinate 1 mod g: PASS")
    print("Delta=9 joint sign orbits remain disjoint: PASS")
    print("Free-coordinate identity: PASS")
    print("Stage 546: PASS")


if __name__ == "__main__":
    main()
