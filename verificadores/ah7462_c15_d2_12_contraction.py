#!/usr/bin/env python3
"""Exact AH.7.462 calculation of d2^(1,2) by cup-contraction with extension class."""
from itertools import combinations
from math import prod
from sympy import Matrix, eye
from sympy.matrices.normalforms import smith_normal_decomp
from sympy.polys.domains import ZZ

DATA = {
    "M1": (Matrix([[-1,0,0,0],[0,-1,0,0],[2,0,1,0],[0,6,0,1]]),
           Matrix([0,0,1,0]), ((2,2,2,2),(2,2))),
    "M2": (Matrix([[-1,0,0,0],[0,1,0,2],[3,0,1,0],[0,0,0,-1]]),
           Matrix([0,1,0,0]), ((2,2),(2,))),
    "M3": (Matrix([[-1,0,0,0],[0,1,0,2],[3,0,1,1],[0,0,0,-1]]),
           Matrix([0,1,0,0]), ((2,2),(2,))),
}

def exterior_power(H, k):
    pairs = list(combinations(range(4), k))
    return Matrix([[H.extract(I,J).det() for J in pairs] for I in pairs]), pairs

def integer_kernel(A):
    D, U, V = smith_normal_decomp(A, domain=ZZ)
    rank = sum(1 for i in range(min(D.rows,D.cols)) if D[i,i] != 0)
    return V[:,rank:]

def quotient_lattice(K, B):
    """Coordinates of B in the integral basis K of its containing lattice."""
    piv = next(rows for rows in combinations(range(K.rows),K.cols)
               if K[list(rows),:].det() != 0)
    X = K[list(piv),:].inv() * B[list(piv),:]
    assert K*X == B
    assert all(x.q == 1 for x in X)
    return X

def smith_data(A):
    D,U,V = smith_normal_decomp(A, domain=ZZ)
    rank = sum(1 for i in range(min(D.rows,D.cols)) if D[i,i] != 0)
    diagonal = tuple(abs(int(D[i,i])) for i in range(rank))
    return D,U,V,diagonal

def in_column_lattice(A,b):
    D0,_,_,_=smith_data(A)
    D1,_,_,_=smith_data(A.row_join(b))
    r0=sum(1 for i in range(min(D0.rows,D0.cols)) if D0[i,i] != 0)
    r1=sum(1 for i in range(min(D1.rows,D1.cols)) if D1[i,i] != 0)
    if r0 != r1:
        return False
    p0=prod(abs(int(D0[i,i])) for i in range(r0))
    p1=prod(abs(int(D1[i,i])) for i in range(r1))
    return p0 == p1

def contraction(a, coeffs, pairs):
    out=Matrix.zeros(4,1)
    for coeff,(j,k) in zip(coeffs,pairs):
        out[j,0] -= coeff*a[k]
        out[k,0] += coeff*a[j]
    return out

def subgroup_order(diagonal, U, generators):
    moduli=[abs(int(diagonal[i,i])) for i in range(min(diagonal.rows,diagonal.cols))]
    assert all(m > 0 for m in moduli)
    residues=[]
    for z in generators:
        uz=U*z
        residues.append(tuple(int(uz[i]) % moduli[i] for i in range(len(moduli))))
    subgroup={(0,)*len(moduli)}
    for g in residues:
        old=list(subgroup)
        subgroup.update(tuple((x[i]+g[i])%moduli[i] for i in range(len(moduli)))
                        for x in old)
    return moduli,residues,len(subgroup)

def main():
    for name,(H,a,(expected_domain,expected_target)) in DATA.items():
        assert H*H == eye(4) and H*a == a
        W,pairs=exterior_power(H.T,2)
        # H^1(C2, Lambda^2 L) = ker(I+W)/(W-I)L.
        K=integer_kernel(W+eye(6))
        X=quotient_lattice(K,W-eye(6))
        DX,_,_,domain_inv=smith_data(X)
        domain_inv=tuple(d for d in domain_inv if d>1)
        assert domain_inv == expected_domain,(name,"domain",domain_inv)
        # H^3(C2,L) = ker(I+H^T)/(H^T-I)L.
        Ktarget=integer_kernel(H.T+eye(4))
        Y=quotient_lattice(Ktarget,H.T-eye(4))
        DY,UY,VY,target_inv=smith_data(Y)
        target_inv=tuple(d for d in target_inv if d>1)
        assert target_inv == expected_target,(name,"target",target_inv)

        # d2 is cup product with the extension class a, followed by
        # the equivariant contraction Lambda^2(L) tensor T -> L.
        image_coords=[]
        for j in range(K.cols):
            c=contraction(a,K[:,j],pairs)
            assert (H.T+eye(4))*c == Matrix.zeros(4,1)
            z=quotient_lattice(Ktarget,c)
            image_coords.append(z)

        # Check that every relation in the source quotient maps to a
        # coboundary in the target quotient; hence the map is well-defined.
        for j in range(X.cols):
            image=sum((X[i,j]*image_coords[i] for i in range(K.cols)),
                      Matrix.zeros(Ktarget.cols,1))
            assert in_column_lattice(Y,image),(name,"map not well-defined",j)

        mods,residues,image_order=subgroup_order(DY,UY,image_coords)
        target_order=prod(mods)
        assert image_order == target_order,(name,"not surjective",residues)
        print(name,"H1 source invariants =",domain_inv,
              "; H3 target invariants =",target_inv,
              "; contraction residues =",residues,
              "; image order =",image_order)
    print("PASS: d2^(1,2) is well-defined and surjective onto H^3(C2,T_i^*) in all three cases.")

if __name__ == "__main__":
    main()
