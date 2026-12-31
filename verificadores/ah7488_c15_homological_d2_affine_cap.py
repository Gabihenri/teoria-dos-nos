#!/usr/bin/env python3
"""AH.7.488: LHS homological d2 as cap with the affine extension class."""
from itertools import combinations
DATA={
 "M1":{"H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
       "K":((1,0),(0,1),(-1,0),(0,-3)),"a":(0,0,1,0),
       "Q":((-2,0,0,0),(0,-2,0,0)),
       "coinv_snf":(2,2,2,2),"quot_snf":(1,1,2,2)},
 "M2":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
       "K":((2,0),(0,1),(-3,0),(0,-1)),"a":(0,1,0,0),
       "Q":((-1,0,0,0),(0,0,0,2)),
       "coinv_snf":(1,1,2,2),"quot_snf":(1,1,1,2)},
 "M3":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
       "K":((1,0),(3,2),(0,1),(-3,-2)),"a":(0,1,0,0),
       "Q":((-2,0,0,0),(3,0,0,1)),
       "coinv_snf":(1,1,2,2),"quot_snf":(1,1,1,2)},
}
PAIRS=tuple(combinations(range(4),2))
def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(len(B)))
                       for j in range(len(B[0]))) for i in range(len(A)))
def transpose(A): return tuple(tuple(A[i][j] for i in range(len(A))) for j in range(len(A[0])))
def wedge(u,v): return tuple(u[i]*v[j]-u[j]*v[i] for i,j in PAIRS)
def ext2(H):
    return tuple(tuple(H[i][k]*H[j][l]-H[i][l]*H[j][k]
                       for k,l in PAIRS) for i,j in PAIRS)
def gcd(a,b):
    while b:a,b=b,a%b
    return abs(a)
def det(A):
    n=len(A)
    if n==0:return 1
    m=[list(map(int,row)) for row in A]; sign=1; prev=1
    for k in range(n-1):
        pivot=next((i for i in range(k,n) if m[i][k]),None)
        if pivot is None:return 0
        if pivot!=k:m[k],m[pivot]=m[pivot],m[k];sign=-sign
        p=m[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                num=m[i][j]*p-m[i][k]*m[k][j]
                assert num%prev==0
                m[i][j]=num//prev
        for i in range(k+1,n):m[i][k]=0
        prev=p
    return sign*m[n-1][n-1]
def minors_gcd(A,k):
    g=0
    for rr in combinations(range(len(A)),k):
        for cc in combinations(range(len(A[0])),k):
            g=gcd(g,det([[A[i][j] for j in cc] for i in rr]))
    return g
def smith(A):
    ds=[1]
    for k in range(1,min(len(A),len(A[0]))+1):
        d=minors_gcd(A,k)
        if d==0:break
        ds.append(d)
    return tuple(ds[i]//ds[i-1] for i in range(1,len(ds)))
def main():
    for name,d in DATA.items():
        H,K,a,Q=d["H"],d["K"],d["a"],d["Q"]
        I4=tuple(tuple(1 if i==j else 0 for j in range(4)) for i in range(4))
        H2=mm(H,H)
        assert H2==I4
        assert tuple(sum(H[i][j]*a[j] for j in range(4)) for i in range(4))==a
        # K columns are anti-invariant and Q records im(H-I) in this basis.
        assert mm(H,K)==tuple(tuple(-z for z in row) for row in K)
        D=tuple(tuple(H[i][j]-(1 if i==j else 0) for j in range(4)) for i in range(4))
        assert mm(K,Q)==D
        W=ext2(H)
        R=tuple(tuple((1 if i==j else 0)-W[i][j] for j in range(6)) for i in range(6))
        B=tuple(tuple(wedge(a,tuple(K[i][j] for i in range(4)))[r]
                      for j in range(2)) for r in range(6))
        assert smith(R)==d["coinv_snf"]
        # The map is well-defined modulo im(R): BQ = -R*(a wedge e_j).
        X=tuple(tuple(-wedge(a,tuple(1 if k==j else 0 for k in range(4)))[i]
                       for j in range(4)) for i in range(6))
        assert mm(R,X)==mm(B,Q)
        C=tuple(tuple(R[i][j] for j in range(6))+tuple(B[i][j] for j in range(2))
                for i in range(6))
        quotient_snf=smith(C)
        assert quotient_snf==d["quot_snf"],(name,quotient_snf)
        print(name,"d2 matrix (wedge coordinates) =",B)
        print(name,"E2_(0,2) SNF =",d["coinv_snf"])
        print(name,"coker(d2) torsion SNF =",quotient_snf)
    print("PASS: integral d2 map induced by cap with the affine extension class.")
    print("Formula: d2([u]) = [a wedge u] in H_0(C2; Lambda^2 L).")
    print("The output is E3_(0,2)=coker(d2), not yet H_2 of the total quotient.")
if __name__=="__main__":main()
