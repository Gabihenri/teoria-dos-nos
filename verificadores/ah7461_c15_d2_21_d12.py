#!/usr/bin/env python3
"""Exact AH.7.461 verification of d2^(2,1) and the target of d2^(1,2)."""
from itertools import combinations
from sympy import Matrix, eye
from sympy.matrices.normalforms import smith_normal_decomp
from sympy.polys.domains import ZZ

DATA = {
    "M1": (Matrix([[-1,0,0,0],[0,-1,0,0],[2,0,1,0],[0,6,0,1]]),
           Matrix([0,0,1,0]),
           [Matrix([1,0,1,0]), Matrix([0,3,0,1])],
           (2,2), (2,2)),
    "M2": (Matrix([[-1,0,0,0],[0,1,0,2],[3,0,1,0],[0,0,0,-1]]),
           Matrix([0,1,0,0]),
           [Matrix([3,0,2,0]), Matrix([0,1,0,1])],
           (2,), (2,)),
    "M3": (Matrix([[-1,0,0,0],[0,1,0,2],[3,0,1,1],[0,0,0,-1]]),
           Matrix([0,1,0,0]),
           [Matrix([3,-1,2,0]), Matrix([0,1,0,1])],
           (2,), (2,)),
}

def integer_kernel(A):
    D, _, V = smith_normal_decomp(A, domain=ZZ)
    rank = sum(1 for i in range(min(D.rows,D.cols)) if D[i,i] != 0)
    return V[:, rank:]

def quotient_in_kernel(K, B):
    if K.cols == 0:
        return ()
    piv = next(rows for rows in combinations(range(K.rows), K.cols)
               if K[list(rows), :].det() != 0)
    X = K[list(piv), :].inv() * B[list(piv), :]
    assert all(x.q == 1 for x in X)
    D, _, _ = smith_normal_decomp(X, domain=ZZ)
    vals = [abs(int(D[i,i])) for i in range(min(D.rows,D.cols))
            if D[i,i] != 0]
    assert len(vals) == K.cols
    return tuple(d for d in vals if d > 1)

def main():
    for name, (H, a, basis, expected_h2, expected_h3) in DATA.items():
        assert H*H == eye(4) and H*a == a
        for lam in basis:
            assert H.T*lam == lam
        values = tuple(int((lam.dot(a)) % 2) for lam in basis)
        assert any(values)
        # H^2(C2,L)=L^+/(I+H^T)L.
        Kplus = integer_kernel(H.T-eye(4))
        h2 = quotient_in_kernel(Kplus, eye(4)+H.T)
        assert h2 == expected_h2, (name, "H2", h2)
        # d2(u lambda)=lambda(a) u^2. A nonzero evaluation gives
        # surjectivity onto H^4(C2,Z)=Z/2.
        assert values in ((1,0),(0,1),(1,1))
        assert len(h2) >= 1
        kernel_order = 2**(len(h2)-1)
        # H^3(C2,L)=ker(I+H^T)/(H^T-I)L.
        Kminus = integer_kernel(H.T+eye(4))
        h3 = quotient_in_kernel(Kminus, H.T-eye(4))
        assert h3 == expected_h3, (name, "H3", h3)
        print(name, "d2^(2,1) evaluation =", values,
              "; H2 invariants =", h2, "; kernel order =", kernel_order,
              "; E2^(3,1) =", h3)
    print("PASS: d2^(2,1) is surjective in all cases; E2^(3,1) is nonzero.")

if __name__ == "__main__":
    main()
