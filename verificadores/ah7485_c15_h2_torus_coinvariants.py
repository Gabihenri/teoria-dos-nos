#!/usr/bin/env python3
"""AH.7.485: coinvariants of H_2(T^4) under the affine involution's linear part."""
from itertools import combinations
DATA={
 "M1":{"H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
       "x":(2,0,2,0),"y":(0,3,0,1),
       "expected_snf":(2,2,2,2,0,0),"cup":(6,0,2,-6,0,2)},
 "M2":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
       "x":(3,0,2,0),"y":(0,2,0,2),
       "expected_snf":(1,1,2,2,0,0),"cup":(6,0,6,-4,0,4)},
 "M3":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
       "x":(3,0,2,1),"y":(3,-2,2,-1),
       "expected_snf":(1,1,2,2,0,0),"cup":(-6,0,-6,4,2,-4)},
}
PAIRS=tuple(combinations(range(4),2))
def det(a):
    n=len(a)
    if n==0:return 1
    m=[list(map(int,row)) for row in a]
    sign=1; prev=1
    for k in range(n-1):
        pivot=next((i for i in range(k,n) if m[i][k]),None)
        if pivot is None:return 0
        if pivot!=k:m[k],m[pivot]=m[pivot],m[k];sign=-sign
        p=m[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                m[i][j]=(m[i][j]*p-m[i][k]*m[k][j])//prev
        for i in range(k+1,n):m[i][k]=0
        prev=p
    return sign*m[n-1][n-1]
def gcd(a,b):
    while b:a,b=b,a%b
    return abs(a)
def minors_gcd(A,k):
    rows=tuple(combinations(range(len(A)),k))
    cols=tuple(combinations(range(len(A[0])),k))
    g=0
    for rr in rows:
        for cc in cols:
            v=det([[A[i][j] for j in cc] for i in rr])
            g=gcd(g,v)
            if g==1:return 1
    return g
def smith_invariants(A):
    ds=[1]
    for k in range(1,7):
        d=minors_gcd(A,k)
        if d==0:break
        ds.append(d)
    inv=[ds[k]//ds[k-1] for k in range(1,len(ds))]
    return tuple(inv+[0]*(6-len(inv)))
def main():
    for name,d in DATA.items():
        H=d["H"]
        W=tuple(tuple(H[i][k]*H[j][l]-H[i][l]*H[j][k]
                      for k,l in PAIRS) for i,j in PAIRS)
        A=tuple(tuple((1 if i==j else 0)-W[i][j] for j in range(6)) for i in range(6))
        assert all(sum(H[i][k]*H[k][j] for k in range(4))==(1 if i==j else 0)
                   for i in range(4) for j in range(4))
        snf=smith_invariants(A)
        assert snf==d["expected_snf"],(name,snf)
        x,y=d["x"],d["y"]
        cup=tuple(x[i]*y[j]-x[j]*y[i] for i,j in PAIRS)
        assert cup==d["cup"],(name,cup)
        # Row functional annihilates (I - wedge^2 H), so it descends to coinvariants.
        assert all(sum(cup[i]*A[i][j] for i in range(6))==0 for j in range(6))
        tors=[z for z in snf if z>1]
        free=sum(z==0 for z in snf)
        print(name,"SNF(I-Λ²H) =",snf,
              "; coinvariants ≅ Z^"+str(free)+" ⊕ "+
              (" ⊕ ".join("Z/"+str(z) for z in tors) if tors else "0"))
        print(name,"cup functional =",cup,"; annihilates relation lattice")
    print("PASS: exact exterior-square coinvariants and cup-functional descent.")
    print("These are E2_{0,2}=H_0(C2;H_2(T4;Z)), not yet H_2 of the quotient.")
if __name__=="__main__":main()
