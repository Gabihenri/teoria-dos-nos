#!/usr/bin/env python3
"""Stage 521: Dehn filling slopes and the Seifert fiber slope of the trefoil."""
from math import gcd

FIBER=(6,1)  # h = mu^6 lambda in meridian-longitude coordinates

def intersection(alpha,beta):
    return abs(alpha[0]*beta[1]-alpha[1]*beta[0])

def primitive(slope):
    return gcd(abs(slope[0]),abs(slope[1]))==1

def filling_fiber_multiplicity(p,q):
    return intersection((p,q),FIBER)

def main():
    assert primitive(FIBER)
    assert intersection((1,0),(0,1))==1
    assert intersection((6,1),FIBER)==0

    # Meridian filling recovers S^3; its slope intersects a regular fiber six times.
    assert filling_fiber_multiplicity(1,0)==1

    # Examples of primitive slopes and their intersection with the regular fiber.
    examples={
        (0,1):6,
        (5,1):1,
        (7,1):1,
        (1,1):5,
        (11,2):1,
        (13,2):1,
        (5,2):7,
    }
    for slope,expected in examples.items():
        assert primitive(slope)
        assert filling_fiber_multiplicity(*slope)==expected

    # For any primitive filling slope (p,q), the intersection number is |p-6q|.
    for p in range(-12,13):
        for q in range(-6,7):
            if (p,q)!=(0,0) and primitive((p,q)):
                assert filling_fiber_multiplicity(p,q)==abs(p-6*q)

    # A zero intersection occurs precisely for the fiber slope (up to sign)
    # among primitive slopes.
    for p in range(-18,19):
        for q in range(-3,4):
            if (p,q)!=(0,0) and primitive((p,q)) and p-6*q==0:
                assert (p,q) in {(6,1),(-6,-1)}

    print("Regular fiber slope (6,1) is primitive: PASS")
    print("Meridian-longitude basis intersection is one: PASS")
    print("Filling intersection formula |p-6q|: PASS")
    print("Meridional filling has intersection one: PASS")
    print("Fiber-slope exceptional case isolated: PASS")
    print("Stage 521: PASS")

if __name__=="__main__":
    main()
