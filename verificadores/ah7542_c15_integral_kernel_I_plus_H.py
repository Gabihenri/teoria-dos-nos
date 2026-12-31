#!/usr/bin/env python3
"""AH.7.542-C15: exact integral kernels of I+H."""
from math import gcd
from functools import reduce

MODELS={
"M1":([[ -1,0,0,0],[0,-1,0,0],[2,0,1,0],[0,6,0,1]],
      [(-1,0,1,0),(0,-1,0,3)]),
"M2":([[-1,0,0,0],[0,1,0,2],[3,0,1,0],[0,0,0,-1]],
      [(2,0,-3,0),(0,-1,0,1)]),
"M3":([[-1,0,0,0],[0,1,0,2],[3,0,1,1],[0,0,0,-1]],
      [(-2,0,3,0),(-1,-3,0,3)])
}

def matvec(A,v):
    return tuple(sum(A[i][j]*v[j] for j in range(4)) for i in range(4))

def main():
    for name,(H,basis) in MODELS.items():
        A=[[H[i][j]+int(i==j) for j in range(4)] for i in range(4)]
        assert all(matvec(A,v)==(0,0,0,0) for v in basis)
        # Check rank 2 by exhibiting a nonzero 2x2 minor and all 3x3 minors zero.
        minors2=[]
        for r1 in range(4):
          for r2 in range(r1+1,4):
           for c1 in range(4):
            for c2 in range(c1+1,4):
             minors2.append(A[r1][c1]*A[r2][c2]-A[r1][c2]*A[r2][c1])
        assert any(x!=0 for x in minors2)
        minors3=[]
        from itertools import combinations
        for rs in combinations(range(4),3):
          for cs in combinations(range(4),3):
            a,b,c=[ [A[r][j] for j in cs] for r in rs]
            minors3.append(a[0]*(b[1]*c[2]-b[2]*c[1])-a[1]*(b[0]*c[2]-b[2]*c[0])+a[2]*(b[0]*c[1]-b[1]*c[0]))
        assert all(x==0 for x in minors3)
        # The two basis vectors are primitive as a rank-two lattice:
        # gcd of all 2x2 coordinate minors is 1.
        lattice_minors=[]
        for i in range(4):
          for j in range(i+1,4):
            lattice_minors.append(basis[0][i]*basis[1][j]-basis[0][j]*basis[1][i])
        assert reduce(gcd,lattice_minors)==1
        print(name,"rank(I+H)=2; integral kernel basis =",basis)
    print("PASS: exact rank and primitive integral kernel bases verified.")
    print("The remaining section stabilizer condition x in Z(N_c), x phi(x)=1 still depends on c,b and is not solved here.")

if __name__=="__main__": main()
