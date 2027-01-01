#!/usr/bin/env python3
"""AH.7.728-C15: all integral intertwiners M1-M2 have even determinant."""
from itertools import product

H1 = ((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1))
H2 = ((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1))

def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)) for i in range(4))

def det4(A):
    # Bareiss exact determinant.
    M=[list(row) for row in A]; sign=1; prev=1
    for k in range(3):
        if M[k][k] == 0:
            pivot=next((i for i in range(k+1,4) if M[i][k]),None)
            if pivot is None:return 0
            M[k],M[pivot]=M[pivot],M[k]; sign=-sign
        p=M[k][k]
        for i in range(k+1,4):
            for j in range(k+1,4):
                M[i][j]=(M[i][j]*p-M[i][k]*M[k][j])//prev
        for i in range(k+1,4): M[i][k]=0
        prev=p
    return sign*M[3][3]

def candidate(A,b,c,u,w,t,s,q):
    return ((2*u,2*t-2*w,0,0),
            (b-s,-q+3*c,b,c),
            (A,3*w,A+3*u,t),
            (s,q,0,0))

def determinant_formula(A,b,c,u,w,t,s,q):
    return 2*(-A*c+b*t-3*c*u)*(q*u-s*t+s*w)

def main():
    checked=0
    for params in product(range(-2,3), repeat=8):
        P=candidate(*params)
        assert mm(P,H1)==mm(H2,P)
        d=det4(P)
        formula=determinant_formula(*params)
        assert d==formula,(params,d,formula)
        assert d%2==0
        checked+=1
    print("PASS:",checked,"integer parameter tuples checked.")
    print("Complete integral intertwiner family:")
    print("P=[[2u,2t-2w,0,0],[b-s,-q+3c,b,c],")
    print("   [A,3w,A+3u,t],[s,q,0,0]].")
    print("Exact determinant identity:")
    print("det(P)=2*(-A*c+b*t-3*c*u)*(q*u-s*t+s*w).")
    print("Hence every integral intertwiner has even determinant.")
    print("CONCLUSION: no P in GL(4,Z) satisfies P H1 = H2 P.")
    print("Therefore no affine conjugacy of the specified torus involutions M1 and M2,")
    print("regardless of the affine translation term beta.")
    print("This does not classify abstract group isomorphisms or identify C15 with either model.")

if __name__ == "__main__":
    main()
