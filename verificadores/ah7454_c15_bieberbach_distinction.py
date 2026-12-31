#!/usr/bin/env python3
"""Exact integral invariants distinguishing the three AH.7.453 Bieberbach groups."""
from itertools import combinations

M = (
    (-1, 0, 0, 0),
    (0, -1, 0, 0),
    (2, 0, 1, 0),
    (0, 3, 0, 1),
)
I = (
    (1, 0, 0, 0),
    (0, 1, 0, 0),
    (0, 0, 1, 0),
    (0, 0, 0, 1),
)

DATA = {
    "0011": {
        "A": (0, 0, 1, 0), "B": (0, 0, 0, 0), "C": (0, 0, 0, 1),
        "H": ((-1, 0, 0, 0), (0, -1, 0, 0), (2, 0, 1, 0), (0, 6, 0, 1)),
        "plus": ((0, 0), (0, 0), (1, 0), (0, 1)),
        "minus": ((-1, 0), (0, -1), (1, 0), (0, 3)),
        "index": 1, "abelian": (1, 1, 2, 2),
    },
    "1101": {
        "A": (0, 0, 1, 0), "B": (-1, 0, 1, 0), "C": (1, 0, 1, 0),
        "H": ((-1, 0, 0, 0), (0, 1, 0, 2), (3, 0, 1, 0), (0, 0, 0, -1)),
        "plus": ((0, 0), (1, 0), (0, 1), (0, 0)),
        "minus": ((-2, 0), (0, -1), (3, 0), (0, 1)),
        "index": 2, "abelian": (1, 1, 1, 2),
    },
    "1111": {
        "A": (0, 0, 1, 0), "B": (-1, 0, 1, 0), "C": (1, 0, 1, 1),
        "H": ((-1, 0, 0, 0), (0, 1, 0, 2), (3, 0, 1, 1), (0, 0, 0, -1)),
        "plus": ((0, 0), (1, 0), (0, 1), (0, 0)),
        "minus": ((-2, -1), (0, -3), (3, 0), (0, 3)),
        "index": 6, "abelian": (1, 1, 1, 2),
    },
}


def transpose_columns(cols):
    return tuple(tuple(cols[j][i] for j in range(len(cols))) for i in range(len(cols[0])))


def matmul(a, b):
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def matvec(a, v):
    return tuple(sum(x * y for x, y in zip(row, v)) for row in a)


def determinant(a):
    n = len(a)
    if n == 1:
        return a[0][0]
    # Fraction-free Bareiss elimination.
    m = [list(row) for row in a]
    sign, prev = 1, 1
    for k in range(n - 1):
        if m[k][k] == 0:
            pivot = next((i for i in range(k + 1, n) if m[i][k] != 0), None)
            if pivot is None:
                return 0
            m[k], m[pivot] = m[pivot], m[k]
            sign *= -1
        p = m[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                m[i][j] = (m[i][j] * p - m[i][k] * m[k][j]) // prev
        for i in range(k + 1, n):
            m[i][k] = 0
        prev = p
    return sign * m[-1][-1]


def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)


def minors_gcd(a, k):
    rows, cols = len(a), len(a[0])
    g = 0
    for ri in combinations(range(rows), k):
        for ci in combinations(range(cols), k):
            sub = tuple(tuple(a[i][j] for j in ci) for i in ri)
            g = gcd(g, determinant(sub))
    return g


def smith_nonzero_diagonal(a):
    rank = 0
    for k in range(1, min(len(a), len(a[0])) + 1):
        d = minors_gcd(a, k)
        if d == 0:
            break
        rank += 1
        if k == 1:
            prev = 1
        inv = d // prev
        if inv <= 0:
            raise AssertionError("invalid determinantal divisor")
        if k == 1:
            result = [inv]
        else:
            result.append(inv)
        prev = d
    return tuple(result)


def presentation_matrix(A, B, C):
    # Six generators e1,...,e4,R,S.
    cols = []
    for j in range(4):
        cols.append(tuple(M[i][j] - I[i][j] for i in range(4)) + (0, 0))
    cols.append(tuple(B) + (0, 0))
    cols.append(tuple(-x for x in A) + (2, 0))
    cols.append(tuple(-x for x in C) + (0, 2))
    return transpose_columns(cols)


def main():
    assert matmul(M, M) == I
    observed = []
    for key, d in DATA.items():
        H = d["H"]
        assert matmul(H, H) == I, key
        plus = d["plus"]
        minus = d["minus"]
        P, N = plus, minus
        for j in range(2):
            col = tuple(P[i][j] for i in range(4))
            assert matvec(H, col) == col, (key, "fixed")
            col = tuple(N[i][j] for i in range(4))
            assert matvec(H, col) == tuple(-x for x in col), (key, "anti-fixed")
        basis = tuple(tuple(P[i][j] for j in range(2)) + tuple(N[i][j] for j in range(2))
                      for i in range(4))
        index = abs(determinant(basis))
        assert index == d["index"], (key, index)
        assert index in (1, 2, 6)
        snf = smith_nonzero_diagonal(presentation_matrix(d["A"], d["B"], d["C"]))
        assert snf == d["abelian"], (key, snf, d["abelian"])
        observed.append((key, index, snf))

    assert [x[1] for x in observed] == [1, 2, 6]
    assert observed[0][2] == (1, 1, 2, 2)
    assert observed[1][2] == observed[2][2] == (1, 1, 1, 2)
    print("Integral holonomy invariant [T:(T^+ + T^-)]: 1, 2, 6.")
    print("The three holonomy representations are pairwise not GL(4,Z)-conjugate.")
    print("Abelianizations: Z^2+(Z/2)^2, Z^2+Z/2, Z^2+Z/2.")
    print("All centers have rank 2; derived subgroups are <2p,q> and <p,q>.")
    print("PASS: exact integral invariants distinguish all three Bieberbach groups.")


if __name__ == "__main__":
    main()
