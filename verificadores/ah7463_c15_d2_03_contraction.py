#!/usr/bin/env python3
"""Exact AH.7.463 verification of d2^(0,3) by contraction."""
from itertools import combinations
from math import prod
from sympy import Matrix, eye
from sympy.matrices.normalforms import smith_normal_decomp
from sympy.polys.domains import ZZ

DATA = {
    "M1": (Matrix([[-1,0,0,0],[0,-1,0,0],[2,0,1,0],[0,6,0,1]]), Matrix([0,0,1,0]), (2,2)),
    "M2": (Matrix([[-1,0,0,0],[0,1,0,2],[3,0,1,0],[0,0,0,-1]]), Matrix([0,1,0,0]), ()),
    "M3": (Matrix([[-1,0,0,0],[0,1,0,2],[3,0,1,1],[0,0,0,-1]]), Matrix([0,1,0,0]), ()),
}

def exterior_power(H,k):
    idx=list(combinations(range(4),k))
    return Matrix([[H.extract(I,J).det() for J in idx] for I in idx]),idx

def integer_kernel(A):
    D,_,V=smith_normal_decomp(A,domain=ZZ)
    rank=sum(1 for i in range(min(D.rows,D.cols)) if D[i,i]!=0)
    return V[:,rank:]

def lattice_coordinates(K,B):
    piv=next(rows for rows in combinations(range(K.rows),K.cols)
             if K[list(rows),:].det()!=0)
    X=K[list(piv),:].inv()*B[list(piv),:]
    assert K*X==B and all(x.q==1 for x in X)
    return X

def smith_data(A):
    D,U,V=smith_normal_decomp(A,domain=ZZ)
    rank=sum(1 for i in range(min(D.rows,D.cols)) if D[i,i]!=0)
    return D,U,V,tuple(abs(int(D[i,i])) for i in range(rank))

def contraction3(a,coeffs,triples,pairs):
    out=Matrix.zeros(6,1)
    pair_index={p:i for i,p in enumerate(pairs)}
    for coeff,(i,j,k) in zip(coeffs,triples):
        out[pair_index[(j,k)],0]+=coeff*a[i]
        out[pair_index[(i,k)],0]-=coeff*a[j]
        out[pair_index[(i,j)],0]+=coeff*a[k]
    return out

def subgroup_order(diagonal,U,generators):
    n=min(diagonal.rows,diagonal.cols)
    moduli=[abs(int(diagonal[i,i])) for i in range(n)]
    residues=[]
    for z in generators:
        uz=U*z
        residues.append(tuple(int(uz[i])%moduli[i] for i in range(n)))
    subgroup={(0,)*n}
    for g in residues:
        old=list(subgroup)
        subgroup.update(tuple((x[i]+g[i])%moduli[i] for i in range(n)) for x in old)
    return moduli,residues,len(subgroup)

def main():
    for name,(H,a,expected_target) in DATA.items():
        assert H*H==eye(4) and H*a==a
        W3,triples=exterior_power(H.T,3)
        W2,pairs=exterior_power(H.T,2)
        K3=integer_kernel(W3-eye(4))
        assert K3.cols==2
        K2=integer_kernel(W2-eye(6))
        X=lattice_coordinates(K2,W2+eye(6))
        DX,UX,_,domain_inv=smith_data(X)
        target_inv=tuple(d for d in domain_inv if d>1)
        assert target_inv==expected_target,(name,target_inv)
        images=[]
        for j in range(K3.cols):
            c=contraction3(a,K3[:,j],triples,pairs)
            assert W2*c==c
            images.append(lattice_coordinates(K2,c))
        mods,residues,image_order=subgroup_order(DX,UX,images)
        target_order=prod(mods)
        assert image_order==(2 if name=="M1" else 1),(name,image_order,residues)
        if name=="M1":
            assert target_order==4 and image_order==2
        else:
            assert target_order==1 and image_order==1
        print(name,"rank E2^(0,3) =",K3.cols,
              "; E2^(2,2) =",target_inv,
              "; contraction residues =",residues,
              "; image order =",image_order,"/",target_order)
    print("PASS: d2^(0,3) has image Z/2 for M1 and is zero for M2,M3.")

if __name__=="__main__":
    main()
