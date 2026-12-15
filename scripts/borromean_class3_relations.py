#!/usr/bin/env python3
"""Exact check of degree-three Borromean Lie relators; standard library only."""
from itertools import product
from fractions import Fraction
from math import gcd

WORDS = list(product((1, 2, 3), repeat=3))

def bracket(a, b):
    out = {}
    for u, cu in a.items():
        for v, cv in b.items():
            out[u + v] = out.get(u + v, 0) + cu * cv
            out[v + u] = out.get(v + u, 0) - cu * cv
    return {w: c for w, c in out.items() if c}

def x(i):
    return {(i,): 1}

def vector(poly):
    return [poly.get(w, 0) for w in WORDS]

def rank(matrix):
    a = [[Fraction(v) for v in row] for row in matrix]
    if not a:
        return 0
    rows, cols = len(a), len(a[0])
    pivot_row = 0
    for col in range(cols):
        pivot = next((r for r in range(pivot_row, rows) if a[r][col]), None)
        if pivot is None:
            continue
        a[pivot_row], a[pivot] = a[pivot], a[pivot_row]
        scale = a[pivot_row][col]
        a[pivot_row] = [v / scale for v in a[pivot_row]]
        for r in range(rows):
            if r != pivot_row and a[r][col]:
                factor = a[r][col]
                a[r] = [u - factor * v for u, v in zip(a[r], a[pivot_row])]
        pivot_row += 1
        if pivot_row == rows:
            break
    return pivot_row

def main():
    relators = [
        bracket(x(1), bracket(x(2), x(3))),
        bracket(x(2), bracket(x(3), x(1))),
        bracket(x(3), bracket(x(1), x(2))),
    ]
    columns = [vector(r) for r in relators]
    matrix = [[columns[j][i] for j in range(3)] for i in range(len(WORDS))]
    assert all(sum(columns[j][i] for j in range(3)) == 0
               for i in range(len(WORDS))), "Jacobi identity failed"
    assert rank(matrix) == 2, "Expected exactly two independent relations"

    # The first two relation vectors generate a primitive rank-two lattice:
    # gcd of all their 2x2 minors is one.
    gcd_minors = 0
    a, b = columns[0], columns[1]
    for i in range(len(WORDS)):
        for j in range(i + 1, len(WORDS)):
            minor = a[i] * b[j] - a[j] * b[i]
            gcd_minors = gcd(gcd_minors, abs(minor))
    assert gcd_minors == 1

    free_lie_degree_3 = (3**3 - 3) // 3
    assert free_lie_degree_3 == 8
    quotient_degree_3_rank = free_lie_degree_3 - rank(matrix)
    assert quotient_degree_3_rank == 6

    print("Jacobi cyclic sum: zero")
    print("Independent degree-three relations: 2")
    print("gcd of 2x2 minors: 1 (primitive relation lattice)")
    print("Free Lie degree-three rank: 8")
    print("Quotient degree-three rank: 6")
    print("All exact integer/rational checks passed.")

if __name__ == "__main__":
    main()
