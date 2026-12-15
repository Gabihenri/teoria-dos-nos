#!/usr/bin/env python3
"""Stage 550: audit arithmetic orbit classification for primitive hyperbolic surgeries.

The cohomological sufficiency statement is proved in the research note from the
classification of central extensions by H^2(Q; Z); this script checks only the
finite arithmetic consequences and orbit separation.
"""
from math import gcd


def candidates(delta: int, P: int):
    """Return admissible (s, q, class) for p=P>0 and p-6q=s*delta."""
    g = gcd(6, delta)
    out = []
    for s in (-1, 1):
        numerator = P - s * delta
        if numerator % 6:
            continue
        q = numerator // 6
        if gcd(abs(q), delta) != 1:
            continue
        assert P % g == 0
        out.append((s, q, (1 % g, s * (P // g))))
    return out


def orbit(pair, g):
    tau, nu = pair
    return {(tau % g, nu), ((-tau) % g, -nu)}


def verify():
    checked = 0
    for delta in range(7, 301):
        g = gcd(6, delta)
        for P in range(1, 301):
            cs = candidates(delta, P)
            assert len({s for s, _, _ in cs}) == len(cs)
            for s, q, cls in cs:
                assert P - 6 * q == s * delta
                assert gcd(abs(q), delta) == 1
                assert cls == (1 % g, s * (P // g))
            if len(cs) == 2:
                assert g in (3, 6)
                assert {s for s, _, _ in cs} == {-1, 1}
                assert orbit(cs[0][2], g).isdisjoint(orbit(cs[1][2], g))
            elif g == 2:
                assert len(cs) <= 1
            checked += 1

    # The explicit Delta=9, P=3 pair from Stages 547-549.
    delta, P = 9, 3
    cs = candidates(delta, P)
    by_sign = {s: (q, cls) for s, q, cls in cs}
    assert by_sign[1] == (-1, (1, 1))
    assert by_sign[-1] == (2, (1, -1))
    assert orbit(by_sign[1][1], 3).isdisjoint(orbit(by_sign[-1][1], 3))

    # No primitive p=0 surgery exists in the hyperbolic range:
    # p=0 forces |q|=Delta/6, and gcd(0,q)=1 forces Delta=6.
    for delta in range(7, 301):
        if delta % 6 == 0:
            q_abs = delta // 6
            assert q_abs > 1

    print(f"Finite arithmetic cases checked: {checked}: PASS")
    print("Primitive-slope criterion and extension coordinates: PASS")
    print("Two admissible signs occur only for g=3 or g=6: PASS")
    print("Joint sign orbits are disjoint when both signs occur: PASS")
    print("Delta=9, P=3 separation: PASS")
    print("No primitive p=0 case for Delta>=7: PASS")
    print("Stage 550: PASS")


if __name__ == "__main__":
    verify()
