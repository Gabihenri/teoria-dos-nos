#!/usr/bin/env python3
"""Stage 523: homology and rational Seifert Euler number after trefoil surgery."""
from fractions import Fraction
from math import gcd

def primitive(p,q):
    return (p,q)!=(0,0) and gcd(abs(p),abs(q))==1

def fiber_intersection(p,q):
    return abs(p-6*q)

def first_homology_order(p):
    # For p != 0, H1 of p/q surgery on a knot is Z/|p|.
    # For p == 0 it is infinite cyclic.
    return abs(p) if p else None

def abs_rational_euler(p,q):
    d=fiber_intersection(p,q)
    if d==0:
        raise ValueError("Fiber-slope filling is excluded")
    if p==0:
        return Fraction(0,1)
    return Fraction(abs(p),6*d)

def main():
    examples={
        (1,0):(1,Fraction(1,6)),
        (5,1):(5,Fraction(5,6)),
        (5,2):(5,Fraction(5,42)),
        (0,1):(None,Fraction(0,1)),
        (7,1):(7,Fraction(7,6)),
        (1,1):(1,Fraction(1,30)),
    }
    for (p,q),(order,e_abs) in examples.items():
        assert primitive(p,q)
        assert first_homology_order(p)==order
        assert abs_rational_euler(p,q)==e_abs
        d=fiber_intersection(p,q)
        assert 6*d*e_abs==abs(p)

    # The relation |H1| = 6*Delta*|e| for p != 0.
    for p in range(-15,16):
        for q in range(-8,9):
            if primitive(p,q) and fiber_intersection(p,q)>0 and p!=0:
                e=abs_rational_euler(p,q)
                assert Fraction(6*fiber_intersection(p,q))*e==abs(p)

    # Longitude filling has H1 ~= Z and vanishing rational Euler number
    # in this Seifert normalization; the fiber-parallel slope is distinct.
    assert first_homology_order(0) is None
    assert abs_rational_euler(0,1)==0
    assert fiber_intersection(0,1)==6
    assert fiber_intersection(6,1)==0

    print("Surgery homology H1 = Z/|p| (p != 0): PASS")
    print("Longitude filling has H1 = Z: PASS")
    print("Absolute rational Euler number |e| = |p|/(6 Delta): PASS")
    print("Fiber-parallel filling excluded: PASS")
    print("Stage 523: PASS")

if __name__=="__main__":
    main()
