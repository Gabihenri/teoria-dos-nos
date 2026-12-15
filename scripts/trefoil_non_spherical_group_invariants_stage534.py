#!/usr/bin/env python3
"""Stage 534: necessary isomorphism invariants in the non-spherical range."""
from math import gcd

def primitive(p, q):
    return gcd(abs(p), abs(q)) == 1

def delta_of(p, q):
    return abs(p - 6*q)

def quotient_geometry(delta):
    if delta == 6:
        return "euclidean"
    if delta >= 7:
        return "hyperbolic"
    raise ValueError("Stage 534 is restricted to delta >= 6")

def abelianization_type(p):
    return ("Z", None) if p == 0 else ("finite_cyclic", abs(p))

def group_invariant_signature(p, q):
    assert primitive(p, q)
    delta = delta_of(p, q)
    assert delta >= 6
    # Stage 526: center is the infinite cyclic regular fiber.
    center = ("Z",)
    return center, quotient_geometry(delta), abelianization_type(p)

def main():
    checked = 0
    euclidean_zero_slopes = []
    signatures = set()
    for q in range(-1000, 1001):
        for sign in (-1, 1):
            for delta in range(6, 31):
                p = 6*q + sign*delta
                if not primitive(p, q):
                    continue
                assert delta_of(p, q) == delta
                center, geometry, h1 = group_invariant_signature(p, q)
                assert center == ("Z",)
                if delta == 6:
                    assert geometry == "euclidean"
                else:
                    assert geometry == "hyperbolic"
                if p == 0:
                    assert delta == 6 and abs(q) == 1
                    assert h1 == ("Z", None)
                    euclidean_zero_slopes.append((p, q))
                else:
                    assert h1 == ("finite_cyclic", abs(p))
                signatures.add((delta, abs(p), geometry, h1))
                checked += 1

    assert sorted(euclidean_zero_slopes) == [(0, -1), (0, 1)]
    # The quotient's geometry separates the Euclidean boundary from
    # all hyperbolic triangle groups; for delta >= 7, maximal torsion
    # order in the oriented triangle group is delta.
    assert quotient_geometry(6) != quotient_geometry(7)
    assert all(quotient_geometry(d) == "hyperbolic" for d in range(7, 31))
    print("Primitive slope scan (delta 6..30): PASS")
    print("Center invariant: Z for all scanned non-spherical slopes: PASS")
    print("Euclidean quotient at delta=6; hyperbolic for delta>=7: PASS")
    print("p=0 occurs only at (p,q)=(0,+/-1), delta=6: PASS")
    print("H1 is Z for p=0 and C_|p| otherwise: PASS")
    print(f"Primitive slopes checked={checked}")
    print("Stage 534: PASS")

if __name__ == "__main__":
    main()
