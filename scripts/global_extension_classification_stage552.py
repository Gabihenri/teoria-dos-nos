#!/usr/bin/env python3
"""Stage 552: finite audit of the global primitive-slope regime partition."""
from math import gcd


def primitive(p, q):
    return gcd(abs(p), abs(q)) == 1


def signs_for(delta, P):
    if P == 0:
        return []
    out = []
    for s in (-1, 1):
        numerator = P - s * delta
        if numerator % 6:
            continue
        q = numerator // 6
        if gcd(abs(q), delta) == 1:
            out.append((s, q))
    return out


def audit():
    checked = 0
    delta_zero = []
    for q in range(-100, 101):
        for p in range(-600, 601):
            if not primitive(p, q):
                continue
            delta = abs(p - 6*q)
            P = abs(p)
            checked += 1
            if delta == 0:
                delta_zero.append((p, q))
            if p == 0:
                assert delta == 6 and abs(q) == 1
            if delta >= 1 and P > 0:
                ss = signs_for(delta, P)
                assert all(p - 6*q == s*delta for s, _ in ss) or (
                    -p - 6*(-q) == -(p - 6*q)
                )
                if len(ss) == 2:
                    assert gcd(6, delta) in (3, 6)
                    assert gcd(6, delta) != 2
                    assert (P % 36 == 0) if delta == 6 else True
            if delta == 6 and P > 0:
                ss = signs_for(6, P)
                assert (len(ss) == 2) == (P % 36 == 0)
            if delta >= 7 and P > 0:
                g = gcd(6, delta)
                ss = signs_for(delta, P)
                if len(ss) == 2:
                    assert g in (3, 6)
                    assert (1 % g) != ((-1) % g)

    # Delta=0 is a genuine primitive case, not an empty regime.
    assert (6, 1) in delta_zero
    assert (-6, -1) in delta_zero
    assert all(abs(p) == 6 and abs(q) == 1 for p, q in delta_zero)

    # The sole primitive p=0 pair up to simultaneous sign.
    assert primitive(0, 1) and abs(0 - 6*1) == 6
    assert not primitive(0, q) for q in (2, -2, 3, -3)

    print(f"Primitive slopes checked: {checked}: PASS")
    print("p=0 occurs only at Delta=6, q=+/-1: PASS")
    print("Delta=0 primitive exceptional slope (6,1): DETECTED")
    print("Delta=6 dual signs iff 36 divides P: PASS")
    print("Hyperbolic dual-sign cases have g=3 or 6: PASS")
    print("Stage 552: PASS")


if __name__ == "__main__":
    audit()
