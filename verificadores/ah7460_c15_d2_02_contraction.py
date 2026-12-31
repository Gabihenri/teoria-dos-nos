#!/usr/bin/env python3
"""Exact AH.7.460 verification of d2^(0,2) by contraction with extension class."""
from itertools import combinations
from sympy import Matrix, eye
from sympy.matrices.normalforms import smith_normal_decomp
from sympy.polys.domains import ZZ

DATA = {
    "M1": (Matrix([[-1,0,0,0],[0,-1,0,0],[2,0,1,0],[0,6,0,1]]),
           Matrix([0,0,1,0])),
    "M2": (Matrix([[-1,0,0,0],[0,1,0,2],[3,0,1,0],[0,0,0,-1]]),
           Matrix([0,1,0,0])),
    "M3": (Matrix([[-1,0,0,0],[0,1,0,2],[3,0,1,1],[0,0,0,-1]]),
           Matrix([0,1,0,0])),
}

def exterior_power(H, k):
    idx = list(combinations(range(4), k))
    return Matrix([[H.extract(I, J).det() for J in idx] for I in idx]), idx

def integer_kernel(A):
    D, U, V = smith_normal_decomp(A, domain=ZZ)
    rank = sum(1 for i in range(min(D.rows,D.cols)) if D[i,i] != 0)
    return V[:, rank:]

def in_column_lattice(A, b):
    D0, _, _ = smith_normal_decomp(A, domain=ZZ)
    D1, _, _ = smith_normal_decomp(A.row_join(b), domain=ZZ)
    r0 = sum(1 for i in range(min(D0.rows,D0.cols)) if D0[i,i] != 0)
    r1 = sum(1 for i in range(min(D1.rows,D1.cols)) if D1[i,i] != 0)
    if r0 != r1:
        return False
    p0 = 1
    p1 = 1
    for i in range(r0):
        p0 *= abs(int(D0[i,i]))
        p1 *= abs(int(D1[i,i]))
    return p0 == p1

def contraction(a, coeffs, pairs):
    out = Matrix.zeros(4,1)
    for coeff, (j,k) in zip(coeffs, pairs):
        out[j,0] -= coeff*a[k]
        out[k,0] += coeff*a[j]
    return out

def main():
    expected = {
        "M1": (False, True),
        "M2": (True, True),
        "M3": (True, True),
    }
    for name, (H,a) in DATA.items():
        assert H*H == eye(4)
        assert H*a == a
        A = eye(4) + H.T
        W, pairs = exterior_power(H.T, 2)
        K = integer_kernel(W-eye(6))
        assert K.cols == 2
        results = []
        contractions = []
        for j in range(K.cols):
            omega = K[:,j]
            c = contraction(a, omega, pairs)
            assert H.T*c == c
            member = in_column_lattice(A,c)
            results.append(member)
            contractions.append(list(c))
            # Every invariant covector has order at most two in H^2(C2,L*).
            assert in_column_lattice(A, 2*c)
        assert tuple(results) == expected[name], (name, results, contractions)
        if name == "M1":
            assert contractions[0] == [0,3,0,1]
            assert contractions[1] == [0,0,0,0]
        elif name == "M2":
            assert contractions[0] == [3,0,2,0]
            assert contractions[1] == [0,0,0,0]
        else:
            assert contractions[0] == [3,0,2,1]
            assert contractions[1] == [0,0,0,0]
        print(name, "invariant bivector basis =", K.tolist())
        print(name, "contractions =", contractions, "; membership in norm lattice =", results)
    print("PASS: d2^(0,2) has image Z/2 for M1 and is zero for M2,M3.")

if __name__ == "__main__":
    main()
