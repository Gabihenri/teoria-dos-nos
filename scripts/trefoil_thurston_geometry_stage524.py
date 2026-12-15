#!/usr/bin/env python3
"""Stage 524: Thurston geometries of Seifert fillings of the trefoil exterior."""
from fractions import Fraction
from math import gcd

def primitive(p,q):
    return (p,q)!=(0,0) and gcd(abs(p),abs(q))==1

def delta(p,q):
    return abs(p-6*q)

def chi_orb(d):
    if d <= 0:
        raise ValueError("Fiber-parallel filling has no positive exceptional multiplicity")
    return Fraction(1,d)-Fraction(1,6)

def e_abs(p,d):
    if d <= 0:
        raise ValueError("Fiber-parallel filling is excluded")
    return Fraction(abs(p),6*d)

def geometry(p,q):
    d=delta(p,q)
    if d==0:
        return "fiber-slope-exception"
    chi=chi_orb(d)
    e=e_abs(p,d)
    if chi>0:
        assert e>0
        return "S3"
    if chi==0:
        return "E3" if e==0 else "Nil"
    assert chi<0 and e>0
    return "SL2R-tilde"

def main():
    # Representative primitive slopes in each geometric regime.
    examples={
        (1,0):("S3",1,Fraction(1,6)),
        (1,1):("S3",5,Fraction(1,30)),
        (12,1):("Nil",6,Fraction(1,3)),
        (0,1):("E3",6,Fraction(0,1)),
        (5,2):("SL2R-tilde",7,Fraction(5,42)),
        (7,1):("S3",1,Fraction(7,6)),
    }
    for (p,q),(kind,d,e) in examples.items():
        assert primitive(p,q)
        assert delta(p,q)==d
        assert e_abs(p,d)==e
        assert geometry(p,q)==kind

    # Every primitive non-fiber slope in a bounded search range obeys
    # the three-way geometry classification.
    counts={"S3":0,"Nil":0,"E3":0,"SL2R-tilde":0}
    for p in range(-30,31):
        for q in range(-10,11):
            if not primitive(p,q):
                continue
            d=delta(p,q)
            if d==0:
                assert (p,q) in {(6,1),(-6,-1)}
                continue
            g=geometry(p,q)
            counts[g]+=1
            if 1<=d<=5:
                assert g=="S3"
            elif d==6:
                assert g==("E3" if p==0 else "Nil")
            else:
                assert g=="SL2R-tilde"

    # For primitive slopes with p=0, q=+/-1, necessarily Delta=6 and e=0.
    for q in (-1,1):
        assert primitive(0,q) and delta(0,q)==6 and e_abs(0,6)==0
        assert geometry(0,q)=="E3"

    # No S2xR or H2xR regime occurs among these fillings:
    # e=0 forces p=0, and then Delta=6.
    print("Spherical-base fillings (Delta 1..5) -> S3: PASS")
    print("Euclidean-base fillings (Delta 6, p!=0) -> Nil: PASS")
    print("Zero surgery (Delta 6, p=0) -> E3: PASS")
    print("Hyperbolic-base fillings (Delta>=7) -> ~SL2R: PASS")
    print("No S2xR or H2xR cases in this slope family: PASS")
    print("Fiber-parallel slope explicitly excluded: PASS")
    print("Bounded primitive-slope sweep:", counts)
    print("Stage 524: PASS")

if __name__=="__main__":
    main()
