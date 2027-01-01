#!/usr/bin/env python3
"""AH.7.749-C15 — exact isometry group of the commutator pairing."""
from itertools import product

V=list(product(range(2), repeat=3))
T=list(product(range(2), repeat=2))

def mat_vec(A,x):
    return tuple(sum(A[i][j]*x[j] for j in range(len(x)))%2 for i in range(len(A)))

def det2(A):
    return (A[0][0]*A[1][1]-A[0][1]*A[1][0])%2

def det3(A):
    a,b,c=A
    return (a[0]*(b[1]*c[2]-b[2]*c[1])
            -a[1]*(b[0]*c[2]-b[2]*c[0])
            +a[2]*(b[0]*c[1]-b[1]*c[0]))%2

def beta(u,v):
    return ((u[0]*v[2]+u[2]*v[0])%2,
            (u[1]*v[2]+u[2]*v[1])%2)

def all_mats(n):
    return [tuple(tuple(bits[i*n+j] for j in range(n)) for i in range(n))
            for bits in product(range(2), repeat=n*n)]

def main():
    gl3=[A for A in all_mats(3) if det3(A)]
    gl2=[B for B in all_mats(2) if det2(B)]
    pairs=[]
    for A in gl3:
        for B in gl2:
            if all(beta(mat_vec(A,u),mat_vec(A,v))==mat_vec(B,beta(u,v))
                   for u in V for v in V):
                pairs.append((A,B))
    assert len(gl3)==168 and len(gl2)==6
    assert len(pairs)==24
    for A,B in pairs:
        # Preservation of ker(Λ²V -> T) means preservation of
        # U=span(e1,e2), so A has block form [[P,q],[0,1]].
        assert A[2][0]==0 and A[2][1]==0 and A[2][2]==1
        P=((A[0][0],A[0][1]),(A[1][0],A[1][1]))
        assert det2(P)==1
        assert B==P
    # Every P in GL(2,2) and q in F2² yields exactly one pair.
    assert len(pairs)==6*4
    print("Exact enumeration: |GL(3,2)|=168, |GL(2,2)|=6.")
    print("Pairing isometry group consists exactly of A=[[P,q],[0,1]], B=P.")
    print("Order = 4*6 = 24; abstractly AGL(2,2) ~= S4.")
    print("PASS: all 24 pairs satisfy the pairing identity; no others do.")
    print("Scope: isometries of beta only; lifting to Aut(N_v) remains open.")
if __name__=="__main__":
    main()
