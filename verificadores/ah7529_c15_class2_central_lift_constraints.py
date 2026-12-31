#!/usr/bin/env python3
"""AH.7.529-C15: class-two central-lift consistency equations for the presentation."""
from itertools import combinations, product

MODELS={
 "M1":{"H":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),"a":(0,0,1,0)},
 "M2":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),"a":(0,1,0,0)},
 "M3":{"H":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),"a":(0,1,0,0)},
}
PAIRS=list(combinations(range(4),2))

def rank_f2(A):
    A=[list(map(lambda x:x&1,row)) for row in A]
    if not A:return 0
    m,n=len(A),len(A[0]);r=0
    for j in range(n):
        p=next((i for i in range(r,m) if A[i][j]),None)
        if p is None:continue
        A[r],A[p]=A[p],A[r]
        for i in range(m):
            if i!=r and A[i][j]:
                A[i]=[x^y for x,y in zip(A[i],A[r])]
        r+=1
        if r==m:break
    return r

def main():
    for name,d in MODELS.items():
        H,a=d["H"],d["a"]
        assert tuple(sum(H[i][k]*H[k][j] for k in range(4)) for j in range(4) for i in range(4)) == tuple(int(i==j) for j in range(4) for i in range(4))
        assert tuple(sum(H[i][j]*a[j] for j in range(4)) for i in range(4))==a
        # Variables: c_ij (six commutators [t_i,t_j]=z^cij),
        # b_j (four conjugation-lift defects), q (square-lift defect).
        n=11; equations=[]
        for j in range(4):
            row=[0]*n
            # Conjugation twice: b(e_j)+b(H e_j)+c(a,e_j)=0 over F2.
            row[6+j]^=1
            for k in range(4):
                row[6+k]^=H[k][j]&1
            for idx,(u,v) in enumerate(PAIRS):
                if u==j: row[idx]^=a[v]&1
                if v==j: row[idx]^=a[u]&1
            equations.append(row)
        # The induced action on translations preserves the commutator form:
        # c(H e_i,H e_j)=c(e_i,e_j).
        for i,j in PAIRS:
            row=[0]*n
            for idx,(u,v) in enumerate(PAIRS):
                coeff=(H[u][i]*H[v][j]+H[v][i]*H[u][j]
                       +int(u==i and v==j)+int(v==i and u==j))&1
                row[idx]^=coeff
            equations.append(row)
        rank=rank_f2(equations)
        solutions=2**(n-rank)
        print(name,"central-lift variables =",n,"consistency equations =",len(equations))
        print(name,"equation rank over F2 =",rank,"solution-space dimension =",n-rank)
        print(name,"number of normalized class-two lift parameter tuples =",solutions)
        # q is unconstrained by conjugation-twice equations; explicitly confirm.
        assert all(row[10]==0 for row in equations)
    print("PASS: conjugation-twice and commutator-form invariance constraints for the class-two ansatz.")
    print("These are presentation-level consistency parameters, not yet H^2 classes modulo coboundaries.")
    print("No completeness claim for arbitrary central extensions and no Whitehead conclusion.")

if __name__=="__main__":main()
