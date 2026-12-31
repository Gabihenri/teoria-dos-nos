#!/usr/bin/env python3
"""Exact Cartan-Leray E2 page for the free affine C2 actions in AH.7.457."""
from itertools import combinations
from sympy import Matrix, eye
from sympy.matrices.normalforms import smith_normal_decomp
from sympy.polys.domains import ZZ

HOLONOMY = {
    "M1": Matrix([[-1,0,0,0],[0,-1,0,0],[2,0,1,0],[0,6,0,1]]),
    "M2": Matrix([[-1,0,0,0],[0,1,0,2],[3,0,1,0],[0,0,0,-1]]),
    "M3": Matrix([[-1,0,0,0],[0,1,0,2],[3,0,1,1],[0,0,0,-1]]),
}
# In each basis, the translation A=R^2 is the fixed primitive vector
# called e3: coordinate 2 for M1, coordinate 1 for M2 and M3.
A_COORD = {"M1": (0,0,1,0), "M2": (0,1,0,0), "M3": (0,1,0,0)}


def exterior_power(H, k):
    idx = list(combinations(range(4), k))
    return Matrix([[H.extract(I, J).det() for J in idx] for I in idx])


def integer_kernel(A):
    D, U, V = smith_normal_decomp(A, domain=ZZ)
    r = sum(1 for i in range(min(D.rows, D.cols)) if D[i, i] != 0)
    return V[:, r:]


def quotient_in_kernel(K, B):
    if K.cols == 0:
        assert B == Matrix.zeros(B.rows, B.cols)
        return ()
    piv = next(rows for rows in combinations(range(K.rows), K.cols)
               if K[list(rows), :].det() != 0)
    X = K[list(piv), :].inv() * B[list(piv), :]
    assert all(x.q == 1 for x in X)
    D, U, V = smith_normal_decomp(X, domain=ZZ)
    vals = [abs(int(D[i, i])) for i in range(min(D.rows, D.cols))
            if D[i, i] != 0]
    assert len(vals) == K.cols, ("unexpected free quotient", vals)
    return tuple(d for d in vals if d > 1)


def c2_groups(H, q):
    A = exterior_power(H.T, q)
    plus = integer_kernel(A - eye(A.rows))
    minus = integer_kernel(A + eye(A.rows))
    even = quotient_in_kernel(plus, A + eye(A.rows))
    odd = quotient_in_kernel(minus, A - eye(A.rows))
    return plus.cols, even, odd


def in_column_lattice(A, b):
    aug = A.row_join(b)
    D0, U0, V0 = smith_normal_decomp(A, domain=ZZ)
    D1, U1, V1 = smith_normal_decomp(aug, domain=ZZ)
    rank0 = sum(1 for i in range(min(D0.rows,D0.cols)) if D0[i,i] != 0)
    rank1 = sum(1 for i in range(min(D1.rows,D1.cols)) if D1[i,i] != 0)
    if rank0 != rank1:
        return False
    # For same rank, compare the gcd of maximal minors via SNF products.
    p0 = 1
    for i in range(rank0): p0 *= abs(int(D0[i,i]))
    p1 = 1
    for i in range(rank1): p1 *= abs(int(D1[i,i]))
    return p0 == p1


def main():
    expected = {
        "M1": [(1,(2,),( )), (2,(2,2),(2,2)), (2,(2,2),(2,2,2,2)),
               (2,(2,2),(2,2)), (1,(2,),())],
        "M2": [(1,(2,),()), (2,(2,),(2,)), (2,(),(2,2)),
               (2,(2,),(2,)), (1,(2,),())],
        "M3": [(1,(2,),()), (2,(2,),(2,)), (2,(),(2,2)),
               (2,(2,),(2,)), (1,(2,),())],
    }
    for name, H in HOLONOMY.items():
        assert H*H == eye(4)
        a = Matrix(A_COORD[name])
        assert H*a == a
        assert not in_column_lattice(eye(4)+H, a), (name, "affine action not free")
        # f(x)=Hx+a/2 is a well-defined free involution of T^4.
        assert (eye(4)+H)*a == 2*a
        data=[]
        for q in range(5):
            data.append(c2_groups(H, q))
        normalized=[]
        for free, even, odd in data:
            normalized.append((free, even, odd))
        assert normalized == expected[name], (name, normalized, expected[name])
        print(name, "E2 rows q=0..4:", normalized)
        print(name, "free affine involution verified; f^2 is translation by a.")
    print("PASS: exact Smith calculations for H^p(C2,H^q(T4,Z)), p>0, q=0..4.")
    print("This is the E2 page only; differentials and multiplicative extensions remain to be computed.")


if __name__ == "__main__":
    main()
