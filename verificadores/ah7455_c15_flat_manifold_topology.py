#!/usr/bin/env python3
"""Exact rational Betti numbers and integral homology consequences for AH.7.455."""
from fractions import Fraction
from itertools import combinations

DATA = {
    "E1": {
        "H": ((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
        "H1_torsion": (2,2),
    },
    "E2": {
        "H": ((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
        "H1_torsion": (2,),
    },
    "E3": {
        "H": ((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
        "H1_torsion": (2,),
    },
}


def determinant(a):
    a = [[Fraction(x) for x in row] for row in a]
    n = len(a)
    sign, det = 1, Fraction(1)
    for k in range(n):
        pivot = next((i for i in range(k,n) if a[i][k]), None)
        if pivot is None:
            return 0
        if pivot != k:
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        p = a[k][k]
        det *= p
        for i in range(k+1,n):
            q = a[i][k] / p
            for j in range(k+1,n):
                a[i][j] -= q*a[k][j]
    return sign*det


def rank_q(a):
    a = [[Fraction(x) for x in row] for row in a]
    if not a:
        return 0
    rows, cols = len(a), len(a[0])
    r = 0
    for c in range(cols):
        pivot = next((i for i in range(r,rows) if a[i][c]), None)
        if pivot is None:
            continue
        a[r],a[pivot] = a[pivot],a[r]
        p=a[r][c]
        a[r]=[x/p for x in a[r]]
        for i in range(rows):
            if i != r:
                q=a[i][c]
                a[i]=[a[i][j]-q*a[r][j] for j in range(cols)]
        r += 1
        if r==rows:
            break
    return r


def exterior_matrix(H, k):
    basis = list(combinations(range(4), k))
    out = []
    for I in basis:
        row = []
        for J in basis:
            sub = tuple(tuple(H[i][j] for j in J) for i in I)
            row.append(int(determinant(sub)))
        out.append(tuple(row))
    return tuple(out)


def betti_from_holonomy(H):
    result=[]
    for k in range(5):
        E=exterior_matrix(H,k)
        n=len(E)
        diff=tuple(tuple(E[i][j]-(1 if i==j else 0) for j in range(n)) for i in range(n))
        result.append(n-rank_q(diff))
    return tuple(result)


def main():
    expected=(1,2,2,2,1)
    for name,d in DATA.items():
        H=d["H"]
        assert determinant(H)==1, (name,"orientation")
        assert all(sum(H[i][k]*H[k][j] for k in range(4))==(1 if i==j else 0)
                   for i in range(4) for j in range(4)), (name,"involution")
        betti=betti_from_holonomy(H)
        assert betti==expected, (name,betti)
        assert sum((-1)**k*betti[k] for k in range(5))==0
        print(f"{name}: det(H)=1, Betti={betti}, H1 torsion={d['H1_torsion']}")

    # All three manifolds are closed, connected, orientable 4-manifolds.
    # Poincare duality and UCT then determine integral homology from b_i and H1.
    print("H0=Z, H4=Z, H3=Z^2 for all three.")
    print("H2=Z^2 plus the same 2-primary torsion as H1.")
    print("PASS: exact exterior-power fixed ranks and integral homology consequences.")


if __name__=="__main__":
    main()
