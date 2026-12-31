#!/usr/bin/env python3
"""AH.7.492: classify extensions 0 -> Z^2 + (Z/2)^r -> B -> Z/2 -> 0."""
from itertools import product,combinations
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
def extension_snf(r,alpha):
    # Generators: x,y,t_1,...,t_r,z. Relations: 2t_j=0 and 2z=alpha.
    cols=3+r
    A=[[0]*cols for _ in range(r+1)]
    for j in range(r):A[j][2+j]=2
    for j,v in enumerate(alpha):A[r][j]=-v
    A[r][-1]=2
    return smith(A)
def torsion_factors(s):return tuple(x for x in s if x>1)
def main():
    for r in (1,2):
        print("r =",r)
        for alpha in product((0,1),repeat=2+r):
            s=extension_snf(r,alpha)
            tor=torsion_factors(s)
            free_part_nonzero=any(alpha[:2])
            expected=tuple([2]*r)
            assert (tor==expected)==free_part_nonzero,(r,alpha,s,tor)
            print("alpha",alpha,"SNF",s,"Tor",tor)
        print("PASS: Tor(B)= (Z/2)^r iff alpha has nonzero free coordinate mod 2.")
    print("Interpretation: the extension class in A/2A must project nontrivially to Z^2/2Z^2.")
if __name__=="__main__":main()
