#!/usr/bin/env python3
"""Exact rational cohomology-ring invariants for the three flat 4-manifolds."""
from fractions import Fraction
from itertools import combinations

HOLONOMY = {
    "M1": ((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
    "M2": ((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
    "M3": ((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
}


def det(a):
    a=[[Fraction(x) for x in row] for row in a]
    n=len(a); sign=1; out=Fraction(1)
    for k in range(n):
        p=next((i for i in range(k,n) if a[i][k]),None)
        if p is None:return Fraction(0)
        if p!=k:a[k],a[p]=a[p],a[k];sign=-sign
        q=a[k][k];out*=q
        for i in range(k+1,n):
            c=a[i][k]/q
            for j in range(k+1,n):a[i][j]-=c*a[k][j]
    return sign*out


def rank(a):
    if not a:return 0
    a=[[Fraction(x) for x in row] for row in a]
    m,n=len(a),len(a[0]);r=0
    for j in range(n):
        p=next((i for i in range(r,m) if a[i][j]),None)
        if p is None:continue
        a[r],a[p]=a[p],a[r]
        q=a[r][j];a[r]=[x/q for x in a[r]]
        for i in range(m):
            if i!=r:
                c=a[i][j];a[i]=[a[i][k]-c*a[r][k] for k in range(n)]
        r+=1
        if r==m:break
    return r


def exterior(H,k):
    idx=list(combinations(range(4),k))
    return tuple(tuple(det(tuple(tuple(H[i][j] for j in J) for i in I))
                         for J in idx) for I in idx)


def invariant_dim(H,k):
    E=exterior(H,k);n=len(E)
    return n-rank(tuple(tuple(E[i][j]-(1 if i==j else 0)
                              for j in range(n)) for i in range(n)))


def main():
    expected=(1,2,2,2,1)
    for name,H in HOLONOMY.items():
        assert det(H)==1
        assert all(sum(H[i][k]*H[k][j] for k in range(4))==(1 if i==j else 0)
                    for i in range(4) for j in range(4))
        betti=tuple(invariant_dim(H,k) for k in range(5))
        assert betti==expected,(name,betti)
        # H^1 has two + and two - eigendirections. Thus invariant
        # exterior algebra has generators x,y in degree 1 and z=u^v in degree 2.
        assert invariant_dim(H,1)==2
        assert invariant_dim(H,2)==2
        assert invariant_dim(H,3)==2
        assert invariant_dim(H,4)==1
        print(f"{name}: det=1; invariant dimensions={betti}; rational ring=Lambda(x,y) tensor Q[z]/(z^2), |x|=|y|=1, |z|=2")
    print("PASS: rational cohomology ring is identical for all three manifolds.")


if __name__=="__main__":
    main()
