#!/usr/bin/env python3
"""AH.7.732-C15 — exact lattice inclusions for D=[Gamma,Gamma] and Z(Gamma)."""
from itertools import combinations
from math import gcd

I=((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1))
MODELS={
 "M1": (((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
        ((0,0,1,0),(0,0,0,1))),
 "M2": (((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
        ((0,1,0,0),(0,0,1,0))),
 "M3": (((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
        ((0,1,0,0),(0,0,1,0))),
}

def det(A):
    n=len(A)
    if n==0:return 1
    a=[list(row) for row in A]; sign=1; prev=1
    for k in range(n-1):
        if a[k][k]==0:
            p=next((i for i in range(k+1,n) if a[i][k]),None)
            if p is None:return 0
            a[k],a[p]=a[p],a[k]; sign=-sign
        pivot=a[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                q=a[i][j]*pivot-a[i][k]*a[k][j]
                assert q%prev==0
                a[i][j]=q//prev
        for i in range(k+1,n):a[i][k]=0
        prev=pivot
    return sign*a[-1][-1]

def gcd_minors(A,k):
    m,n=len(A),len(A[0]); g=0
    for rs in combinations(range(m),k):
        for cs in combinations(range(n),k):
            g=gcd(g,abs(det([[A[i][j] for j in cs] for i in rs])))
    return g

def invariants(A,rank):
    ds=[gcd_minors(A,k) for k in range(1,rank+1)]
    assert all(x>0 for x in ds)
    out=[]
    for i,d in enumerate(ds):
        out.append(d//(ds[i-1] if i else 1))
    return tuple(out),ds[-1]

def rank4(A):
    return gcd_minors(A,4)!=0

def main():
    expected={"M1":((2,2),(1,1,2,2)),
              "M2":((1,2),(1,1,2,2)),
              "M3":((1,2),(1,1,2,2))}
    for name,(H,Z) in MODELS.items():
        K=tuple(tuple(H[i][j]-I[i][j] for j in range(4)) for i in range(4))
        D=tuple(tuple(K[i][j] for j in range(4) if any(K[r][j] for r in range(4))) for i in range(4))
        Zcols=tuple(tuple(Z[j][i] for j in range(2)) for i in range(4))
        DZ=tuple(tuple(D[i][j] for j in range(2))+tuple(Zcols[i][j] for j in range(2)) for i in range(4))
        d_inv,_=invariants(D,2)
        dz_inv,index=invariants(DZ,4)
        assert d_inv==expected[name][0],(name,d_inv)
        assert dz_inv==expected[name][1],(name,dz_inv)
        assert index==4
        assert rank4(DZ)
        # rank(D)=rank(Z)=2 and rank(D|Z)=4 imply D cap Z = {0}.
        print(f"{name}: SNF inclusion [D in Lambda] = {d_inv}; Lambda/D has torsion {d_inv}")
        print(f"{name}: SNF [D|Z] = {dz_inv}; [Lambda:D+Z] = {index}; D cap Z = 0")
        print(f"{name}: Lambda/Z ~= Z^2 (Z is primitive); Lambda/(D+Z) ~= C2 x C2")
    assert expected["M1"][0] != expected["M2"][0]
    assert expected["M2"][0] == expected["M3"][0]
    print("PASS: exact determinantal divisors, lattice ranks, and indices.")
    print("Scope: encoded Bieberbach models only; no identification of the original C15 gluing.")

if __name__=="__main__":
    main()
