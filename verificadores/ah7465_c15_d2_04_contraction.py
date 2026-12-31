#!/usr/bin/env python3
"""Exact AH.7.465 verification of d2^(0,4) by integral Smith forms."""
from itertools import combinations
from math import prod
from sympy import Matrix, eye
from sympy.matrices.normalforms import smith_normal_decomp
from sympy.polys.domains import ZZ

DATA = {
    "M1": (Matrix([[-1,0,0,0],[0,-1,0,0],[2,0,1,0],[0,6,0,1]]),
           Matrix([0,0,1,0]), Matrix([[1,0],[0,1],[0,0],[0,0]]), (2,2)),
    "M2": (Matrix([[-1,0,0,0],[0,1,0,2],[3,0,1,0],[0,0,0,-1]]),
           Matrix([0,1,0,0]), Matrix([[0,0],[1,0],[0,1],[0,0]]), (1,2)),
    "M3": (Matrix([[-1,0,0,0],[0,1,0,2],[3,0,1,1],[0,0,0,-1]]),
           Matrix([0,1,0,0]), Matrix([[0,0],[1,0],[0,1],[0,0]]), (1,2)),
}

def exterior_power(H,k):
    idx=list(combinations(range(4),k))
    return Matrix([[H.extract(I,J).det() for J in idx] for I in idx]),idx

def smith(A):
    D,U,V=smith_normal_decomp(A,domain=ZZ)
    n=min(D.rows,D.cols)
    rank=sum(1 for i in range(n) if D[i,i]!=0)
    return D,U,V,tuple(abs(int(D[i,i])) for i in range(rank))

def main():
    for name,(H,a,K,expected_snf) in DATA.items():
        assert H*H==eye(4) and H*a==a and H.det()==1
        W3,triples=exterior_power(H.T,3)
        W4,_=exterior_power(H.T,4)
        assert W4==Matrix([[1]])
        # K is the full integral invariant lattice ker(W3-I).
        assert (W3-eye(4))*K==Matrix.zeros(4,2)
        if name=="M1":
            assert K==Matrix([[1,0],[0,1],[0,0],[0,0]])
        else:
            assert K==Matrix([[0,0],[1,0],[0,1],[0,0]])
        # E2^(2,3) = ker(W3-I) / (I+W3) Z^4.
        piv=[0,1] if name=="M1" else [1,2]
        X=K[piv,:].inv()*(eye(4)+W3)[piv,:]
        assert K*X==(eye(4)+W3)
        D,U,V,snf=smith(X)
        assert snf==expected_snf,(name,snf)
        torsion=tuple(d for d in snf if d>1)
        expected_torsion=(2,2) if name=="M1" else (2,)
        assert torsion==expected_torsion,(name,torsion)
        # i_a(e1234) = a1 e234 - a2 e134 + a3 e124 - a4 e123.
        c=Matrix([-a[3],a[2],-a[1],a[0]])
        assert W3*c==c
        z=K[piv,:].inv()*c[piv,:]
        # Smith coordinates of the contraction class.
        uz=U*z
        moduli=[abs(int(D[i,i])) for i in range(2)]
        residue=tuple(int(uz[i])%moduli[i] for i in range(2))
        image_order=2 if any(residue) else 1
        target_order=prod(moduli)
        assert image_order==2 and target_order==(4 if name=="M1" else 2)
        print(name,"E2^(0,4)=Z; E2^(2,3) torsion",torsion,
              "; contraction Smith residue",residue,
              "; image",image_order,"/",target_order)
    print("PASS: d2^(0,4) has image Z/2 in all models; E3^(0,4)=2Z.")

if __name__=="__main__":
    main()
