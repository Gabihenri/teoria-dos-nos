#!/usr/bin/env python3
"""AH.7.730-C15 — abstract non-isomorphism of the encoded Bieberbach groups M1/M3."""
from itertools import product

H1=((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1))
H3=((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1))
A1=(0,0,1,0)
A3=(0,1,0,0)
I=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))

def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(4))
                       for j in range(4)) for i in range(4))

def mv(A,v):
    return tuple(sum(A[i][j]*v[j] for j in range(4)) for i in range(4))

def det(A):
    M=[list(row) for row in A]; sign=1; prev=1
    for k in range(3):
        if M[k][k]==0:
            p=next((i for i in range(k+1,4) if M[i][k]),None)
            if p is None:return 0
            M[k],M[p]=M[p],M[k]; sign=-sign
        pivot=M[k][k]
        for i in range(k+1,4):
            for j in range(k+1,4):
                M[i][j]=(M[i][j]*pivot-M[i][k]*M[k][j])//prev
        for i in range(k+1,4):M[i][k]=0
        prev=pivot
    return sign*M[3][3]

def intertwiner(a,b,c,d,r,s,g,h):
    e=2*c-2*a-3*r
    f=6*d-2*b-3*s
    return ((r,s,0,0),(g-e,3*h-f,g,h),(a,b,c,d),(e,f,0,0))

def main():
    # Verify the extension data: Gamma_i/Z^4 is C2 and conjugation
    # on the characteristic translation subgroup is represented by H_i.
    for H,A in ((H1,A1),(H3,A3)):
        assert mm(H,H)==I
        assert mv(H,A)==A
    # Verify exact parametrized intertwiners and the determinant factor.
    count=0
    for vals in product(range(-1,2),repeat=8):
        a,b,c,d,r,s,g,h=vals
        P=intertwiner(*vals)
        assert mm(P,H1)==mm(H3,P)
        assert det(P)==2*(c*h-d*g)*(-a*s+b*r+c*s-3*d*r)
        count+=1
    # The universal determinant identity has a factor 2, hence no
    # integer intertwiner is unimodular. Finite checks are sanity checks only.
    print("AH.7.730-C15 PASS")
    print("Extension checks: H_i^2=I and H_i a_i=a_i for i=1,3.")
    print(f"Parametrization sanity checks: {count}; exact determinant factorization retained.")
    print("Theorem input: in a Bieberbach group the translation lattice is characteristic.")
    print("Any abstract isomorphism must therefore induce P in GL(4,Z) intertwining H1 and H3.")
    print("AH.729 proves every such integral intertwiner has even determinant: no abstract isomorphism.")

if __name__=="__main__":
    main()
