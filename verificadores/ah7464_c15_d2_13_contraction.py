#!/usr/bin/env python3
"""Exact AH.7.464 verification of d2^(1,3) by cup-contraction."""
from itertools import combinations
from math import prod
from sympy import Matrix, eye
from sympy.matrices.normalforms import smith_normal_decomp
from sympy.polys.domains import ZZ

DATA = {
    "M1": (Matrix([[-1,0,0,0],[0,-1,0,0],[2,0,1,0],[0,6,0,1]]), Matrix([0,0,1,0]),
           ((2,2),(2,2,2,2))),
    "M2": (Matrix([[-1,0,0,0],[0,1,0,2],[3,0,1,0],[0,0,0,-1]]), Matrix([0,1,0,0]),
           ((2,),(2,2))),
    "M3": (Matrix([[-1,0,0,0],[0,1,0,2],[3,0,1,1],[0,0,0,-1]]), Matrix([0,1,0,0]),
           ((2,),(2,2))),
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

def in_column_lattice(A,b):
    D0,_,_,_=smith_data(A); D1,_,_,_=smith_data(A.row_join(b))
    r0=sum(1 for i in range(min(D0.rows,D0.cols)) if D0[i,i]!=0)
    r1=sum(1 for i in range(min(D1.rows,D1.cols)) if D1[i,i]!=0)
    if r0!=r1:return False
    p0=prod(abs(int(D0[i,i])) for i in range(r0))
    p1=prod(abs(int(D1[i,i])) for i in range(r1))
    return p0==p1

def contraction(a,coeffs,triples,pairs):
    out=Matrix.zeros(6,1); pos={p:i for i,p in enumerate(pairs)}
    for c,(i,j,k) in zip(coeffs,triples):
        out[pos[(j,k)],0]+=c*a[i]
        out[pos[(i,k)],0]-=c*a[j]
        out[pos[(i,j)],0]+=c*a[k]
    return out

def image_order(D,U,generators):
    n=min(D.rows,D.cols)
    moduli=[abs(int(D[i,i])) for i in range(n)]
    residues=[tuple(int((U*z)[i])%moduli[i] for i in range(n)) for z in generators]
    subgroup={(0,)*n}
    for g in residues:
        old=list(subgroup)
        subgroup.update(tuple((x[i]+g[i])%moduli[i] for i in range(n)) for x in old)
    return residues,len(subgroup),prod(moduli)

def main():
    for name,(H,a,(expected_source,expected_target)) in DATA.items():
        assert H*H==eye(4) and H*a==a
        W3,triples=exterior_power(H.T,3)
        W2,pairs=exterior_power(H.T,2)
        # H^1(C2,Lambda^3 L) = ker(I+W3)/(W3-I)Lambda^3 L.
        K3=integer_kernel(W3+eye(4))
        X=lattice_coordinates(K3,W3-eye(4))
        DX,UX,_,source_inv=smith_data(X)
        source_inv=tuple(d for d in source_inv if d>1)
        assert source_inv==expected_source,(name,"source",source_inv)
        # H^3(C2,Lambda^2 L) = ker(I+W2)/(W2-I)Lambda^2 L.
        K2=integer_kernel(W2+eye(6))
        Y=lattice_coordinates(K2,W2-eye(6))
        DY,UY,_,target_inv=smith_data(Y)
        target_inv=tuple(d for d in target_inv if d>1)
        assert target_inv==expected_target,(name,"target",target_inv)
        images=[]
        for j in range(K3.cols):
            c=contraction(a,K3[:,j],triples,pairs)
            assert (W2+eye(6))*c==Matrix.zeros(6,1)
            images.append(lattice_coordinates(K2,c))
        # Relations of the source quotient must map to target coboundaries.
        for j in range(X.cols):
            im=sum((X[i,j]*images[i] for i in range(K3.cols)),Matrix.zeros(K2.cols,1))
            assert in_column_lattice(Y,im),(name,"not well-defined",j)
        residues,im_order,target_order=image_order(DY,UY,images)
        source_order=prod(source_inv)
        assert im_order==source_order,(name,"not injective",im_order,source_order)
        assert target_order==(16 if name=="M1" else 4)
        assert im_order==(4 if name=="M1" else 2)
        print(name,"source",source_inv,"target",target_inv,
              "Smith residues",residues,"image",im_order,"/",target_order)
    print("PASS: d2^(1,3) is well-defined and injective in all three models.")

if __name__=="__main__":
    main()
