#!/usr/bin/env python3
"""Stage 522: orbifold base after Dehn filling the trefoil exterior."""
from math import gcd
from fractions import Fraction

def primitive(p,q):
    return (p,q)!=(0,0) and gcd(abs(p),abs(q))==1

def delta(p,q):
    return abs(p-6*q)

def orbifold_euler(delta_value):
    if delta_value < 1:
        raise ValueError("The fiber slope (Delta=0) is excluded from this formula")
    return Fraction(1,delta_value)-Fraction(1,6)

def orbifold_type(value):
    if value > 0:
        return "spherical"
    if value == 0:
        return "euclidean"
    return "hyperbolic"

def main():
    # The filled base is S^2(2,3,Delta), with order 1 meaning no cone point.
    expected={
        1: Fraction(5,6),
        2: Fraction(1,3),
        3: Fraction(1,6),
        4: Fraction(1,12),
        5: Fraction(1,30),
        6: Fraction(0,1),
        7: Fraction(-1,42),
        12: Fraction(-1,12),
    }
    for d,value in expected.items():
        assert orbifold_euler(d)==value

    assert all(orbifold_type(orbifold_euler(d))=="spherical" for d in range(1,6))
    assert orbifold_type(orbifold_euler(6))=="euclidean"
    assert all(orbifold_type(orbifold_euler(d))=="hyperbolic" for d in range(7,30))

    # Verify the classification through primitive Dehn slopes.
    slopes=[(1,0),(0,1),(1,1),(5,1),(5,2),(6,1),(7,1),(11,2)]
    for p,q in slopes:
        assert primitive(p,q)
        d=delta(p,q)
        if d:
            assert orbifold_euler(d)==Fraction(1,d)-Fraction(1,6)

    # Delta=0 occurs only at the primitive fiber slopes (+/-)(6,1).
    for p in range(-30,31):
        for q in range(-6,7):
            if primitive(p,q) and delta(p,q)==0:
                assert (p,q) in {(6,1),(-6,-1)}

    # For Delta=1 the added core is regular; the notation S^2(2,3,1)
    # is shorthand for S^2(2,3), not a third cone point.
    assert orbifold_euler(1)==Fraction(5,6)
    print("Orbifold Euler characteristic formula: PASS")
    print("Spherical range Delta=1,...,5: PASS")
    print("Euclidean case Delta=6: PASS")
    print("Hyperbolic range Delta>=7: PASS")
    print("Fiber slope Delta=0 excluded: PASS")
    print("Stage 522: PASS")

if __name__=="__main__":
    main()
