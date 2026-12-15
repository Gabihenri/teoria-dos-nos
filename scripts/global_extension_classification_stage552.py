#!/usr/bin/env python3
"""Stage 552: finite audit of the primitive-slope regime partition."""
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
                assert abs(p) == 6 and abs(q) == 1
            if p == 0:
                assert delta == 6 and abs(q) == 1
            if delta == 6 and P > 0:
                ss = signs_for(6, P)
                assert (len(ss) == 2) == (P % 36 == 0)
            if delta >= 7 and P > 0:
                g = gcd(6, delta)
                ss = signs_for(delta, P)
                if len(ss) == 2:
                    assert g in (3, 6)
                    assert 1 % g != (-1) % g

    assert set(delta_zero) == {(6, 1), (-6, -1)}
    assert primitive(0, 1) and abs(0 - 6*1) == 6
    for q in (2, -2, 3, -3):
        assert not primitive(0, q)

    print(f"Primitive slopes checked: {checked}: PASS")
    print("p=0 occurs only at Delta=6, q=+/-1: PASS")
    print("Delta=0 primitive exceptional slope (6,1): DETECTED")
    print("Delta=6 dual signs iff 36 divides P: PASS")
    print("Hyperbolic dual-sign cases have gcd(6,Delta)=3 or 6: PASS")
    print("Stage 552: PASS")


if __name__ == "__main__":
    audit()
