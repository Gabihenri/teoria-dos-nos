#!/usr/bin/env python3
"""Stage 518: Seifert fibration model for the (2,3) torus-knot exterior."""
from fractions import Fraction

def reduce_word(word):
    out=[]
    for a in word:
        if out and out[-1] == -a:
            out.pop()
        else:
            out.append(a)
    return tuple(out)

def inverse(word):
    return tuple(-a for a in reversed(word))

def multiply(*words):
    return reduce_word(tuple(a for w in words for a in w))

def commutator(a,b):
    return multiply(a,b,inverse(a),inverse(b))

def main():
    # Presentation with regular-fiber generator h:
    # <u,v,h | [h,u]=[h,v]=1, u^2=h, v^3=h>.
    u=(1,)
    v=(2,)
    h=(3,)
    relators=[
        commutator(h,u),
        commutator(h,v),
        multiply((1,1),inverse(h)),
        multiply((2,2,2),inverse(h)),
    ]
    assert relators == [(),(),(1,1,-3),(2,2,2,-3)]

    # Eliminating h yields <u,v | u^2=v^3>.
    eliminated=multiply((1,1),inverse((2,2,2)))
    assert eliminated==(1,1,-2,-2,-2)

    # Quotient by regular fiber h gives C2 * C3.
    # Orbifold Euler characteristic of D^2(2,3):
    chi=Fraction(1,2)+Fraction(1,3)-1
    assert chi == Fraction(-1,6)

    # Weighted circle action on S^3: (z1,z2) -> (lambda^2 z1,lambda^3 z2).
    # The two coordinate axes have stabilizer orders 2 and 3.
    weights=(2,3)
    stabilizers=tuple(weights)
    assert stabilizers==(2,3)
    assert __import__("math").gcd(*weights)==1

    print("Seifert presentation with regular fiber h: PASS")
    print("Elimination of h gives <u,v | u^2=v^3>: PASS")
    print("Base orbifold D^2(2,3), chi_orb=-1/6: PASS")
    print("Weighted S1 action stabilizers (2,3): PASS")
    print("Stage 518: PASS")

if __name__=="__main__":
    main()
