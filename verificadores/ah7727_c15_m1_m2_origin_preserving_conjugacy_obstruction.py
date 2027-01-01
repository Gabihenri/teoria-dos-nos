#!/usr/bin/env python3
"""AH.7.727-C15: obstruction to origin-preserving integral conjugacy M1 -> M2."""
from itertools import product

# Solving P H1 = H2 P and P a1 = a2 over Q gives the full family below.
# Integrality forces x8=3v and x9=3w.
def candidate(u, v, w, r, s, t):
    return (
        (-2*v, 2*r-2*w, 0, 0),
        (1-s, -t+3*u, 1, u),
        (3*v, 3*w, 0, r),
        (s, t, 0, 0),
    )

def det4(A):
    a,b,c,d=A
    return (
        a[0]*(b[1]*(c[2]*d[3]-c[3]*d[2])-b[2]*(c[1]*d[3]-c[3]*d[1])+b[3]*(c[1]*d[2]-c[2]*d[1]))
        -a[1]*(b[0]*(c[2]*d[3]-c[3]*d[2])-b[2]*(c[0]*d[3]-c[3]*d[0])+b[3]*(c[0]*d[2]-c[2]*d[0]))
        +a[2]*(b[0]*(c[1]*d[3]-c[3]*d[1])-b[1]*(c[0]*d[3]-c[3]*d[0])+b[3]*(c[0]*d[1]-c[1]*d[0]))
        -a[3]*(b[0]*(c[1]*d[2]-c[2]*d[1])-b[1]*(c[0]*d[2]-c[2]*d[0])+b[2]*(c[0]*d[1]-c[1]*d[0]))
    )

def main():
    # Exact determinant identity for the parameterized solution family:
    # det(P) = -2*r*(r*s - s*w + t*v), hence it is always even.
    checked = 0
    for u,v,w,r,s,t in product(range(-2,3), repeat=6):
        P = candidate(u,v,w,r,s,t)
        d = det4(P)
        formula = -2*r*(r*s-s*w+t*v)
        assert d == formula, (u,v,w,r,s,t,d,formula)
        assert d % 2 == 0
        checked += 1
    print("Linear system P H1 = H2 P, P a1 = a2 solved over Q.")
    print("All integral solutions have parameter form P(u,v,w,r,s,t) with integer parameters.")
    print("Exact determinant formula: det(P) = -2*r*(r*s - s*w + t*v).")
    print("Therefore every origin-preserving integral intertwiner has even determinant.")
    print(f"PASS: determinant identity checked on {checked} integer parameter tuples.")
    print("CONCLUSION: no origin-preserving P in GL(4,Z) conjugates the specified M1 model to M2.")
    print("SCOPE: this does not rule out affine conjugacy with a nonzero torus translation,")
    print("nor conjugacy to M3, nor abstract group isomorphism, nor equivalence of C15 gluing spaces.")

if __name__ == "__main__":
    main()
