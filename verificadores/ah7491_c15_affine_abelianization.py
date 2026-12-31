#!/usr/bin/env python3
"""AH.7.491: independent abelianization from the affine crystallographic presentation."""
from itertools import combinations
DATA={
 "M1":{"H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),"a":(0,0,1,0),"snf":(1,2,2)},
 "M2":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),"a":(0,1,0,0),"snf":(1,1,2)},
 "M3":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),"a":(0,1,0,0),"snf":(1,1,2)},
}
def gcd(a,b):
    while b:a,b=b,a%b
    return abs(a)
def det(A):
    n=len(A)
    if n==0:return 1
    m=[list(map(int,row)) for row in A];sgn=1;prev=1
    for k in range(n-1):
        pivot=next((i for i in range(k,n) if m[i][k]),None)
        if pivot is None:return 0
        if pivot!=k:m[k],m[pivot]=m[pivot],m[k];sgn=-sgn
        p=m[k][k]
        for i in range(k+1,n):
            for j in range(k+1,n):
                z=m[i][j]*p-m[i][k]*m[k][j]
                assert z%prev==0
                m[i][j]=z//prev
        for i in range(k+1,n):m[i][k]=0
        prev=p
    return sgn*m[-1][-1]
def smith(A):
    rows=len(A);cols=len(A[0]);ds=[1]
    for k in range(1,min(rows,cols)+1):
        g=0
        for rr in combinations(range(rows),k):
            for cc in combinations(range(cols),k):
                g=gcd(g,det([[A[i][j] for j in cc] for i in rr]))
        if g==0:break
        ds.append(g)
    return tuple(ds[i]//ds[i-1] for i in range(1,len(ds)))
def main():
    for name,d in DATA.items():
        H,a=d["H"],d["a"]
        # Columns: four commutators gT(v)g^-1T(-Hv), plus 2g-T(a).
        A=[[0]*5 for _ in range(5)]
        for i in range(4):
            for j in range(4):
                A[i][j]=H[i][j]-(1 if i==j else 0)
        for i in range(4):A[i][4]=-a[i]
        A[4][4]=2
        snf=smith(A)
        assert snf==d["snf"],(name,snf)
        rank=len(snf)
        torsion=tuple(x for x in snf if x>1)
        free_rank=5-rank
        assert free_rank==2
        print(name,"relation matrix =",tuple(tuple(row) for row in A))
        print(name,"Smith =",snf,"; H1 =", "Z^2"+(" + "+" + ".join("Z/"+str(x) for x in torsion) if torsion else ""))
    print("PASS: H1 abelianization independently derived from commutator and affine-square relations.")
if __name__=="__main__":main()
