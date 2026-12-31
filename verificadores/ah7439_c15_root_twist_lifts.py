#!/usr/bin/env python3
"""Exact CRT/root-of-unity lift obstruction for C15. Stdlib only."""
from fractions import Fraction
from itertools import product
from math import lcm

DS = (1, 3, 5, 15)
PHI = {
    1: (-1, 1),
    3: (1, 1, 1),
    5: (1, 1, 1, 1, 1),
    15: (1, -1, 0, 1, -1, 1, 0, -1, 1),
}
DEG = {d: len(PHI[d]) - 1 for d in DS}


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def rem_monic(a, modulus):
    a = list(a) + [0] * max(0, len(modulus) - len(a))
    a = trim(a)
    n = len(modulus) - 1
    while len(a) > n:
        c = a[-1]
        shift = len(a) - len(modulus)
        if c:
            for j in range(n):
                a[shift + j] -= c * modulus[j]
        a.pop()
    return a + [0] * (n - len(a))


def determinant_bareiss(matrix):
    a = [list(map(int, row)) for row in matrix]
    n = len(a)
    sign, previous = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot_row = next((r for r in range(k + 1, n) if a[r][k]), None)
            if pivot_row is None:
                return 0
            a[k], a[pivot_row] = a[pivot_row], a[k]
            sign *= -1
        pivot = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * pivot - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = pivot
    return sign * a[-1][-1]


def invert_matrix(a):
    n = len(a)
    aug = [
        [Fraction(x) for x in row]
        + [Fraction(int(i == j)) for j in range(n)]
        for i, row in enumerate(a)
    ]
    for col in range(n):
        pivot = next((r for r in range(col, n) if aug[r][col]), None)
        if pivot is None:
            raise ArithmeticError("evaluation matrix is singular")
        aug[col], aug[pivot] = aug[pivot], aug[col]
        q = aug[col][col]
        aug[col] = [x / q for x in aug[col]]
        for r in range(n):
            if r == col:
                continue
            q = aug[r][col]
            if q:
                aug[r] = [x - q * y for x, y in zip(aug[r], aug[col])]
    return [row[n:] for row in aug]


def mat_vec(a, v):
    return [
        sum((x * y for x, y in zip(row, v)), Fraction(0))
        for row in a
    ]


def target_component(d, sign, exponent, kind):
    base = [1]
    if kind == "eta2" and d == 15:
        base = [2, 1] + [0] * 12 + [1]  # 2 + t + t^14
    elif kind == "u5" and d == 5:
        base = [1, 0, 1, 1]             # 1 + t^2 + t^3
    twist = [0] * exponent + base
    return rem_monic([sign * x for x in twist], PHI[d])


def main():
    # M sends the 15 coefficients of P(t), deg(P)<15, to the
    # concatenated remainders modulo Phi_1, Phi_3, Phi_5, Phi_15.
    columns = []
    for j in range(15):
        column = []
        monomial = [0] * j + [1]
        for d in DS:
            column.extend(rem_monic(monomial, PHI[d]))
        columns.append(column)
    matrix = [
        [columns[j][i] for j in range(15)]
        for i in range(15)
    ]
    determinant = determinant_bareiss(matrix)
    assert determinant == 30375
    inverse = invert_matrix(matrix)

    for kind in ("eta2", "u5"):
        tested = integral_lifts = 0
        denominator_histogram = {}
        choices = [
            [(sign, exponent) for sign in (1, -1) for exponent in range(d)]
            for d in DS
        ]
        for twist_tuple in product(*choices):
            target = []
            for d, (sign, exponent) in zip(DS, twist_tuple):
                target.extend(target_component(d, sign, exponent, kind))
            coefficients = mat_vec(inverse, target)
            denominator = 1
            for coefficient in coefficients:
                denominator = lcm(denominator, coefficient.denominator)
            denominator_histogram[denominator] = (
                denominator_histogram.get(denominator, 0) + 1
            )
            tested += 1
            if denominator == 1:
                integral_lifts += 1

        print(
            f"{kind}: tested={tested}, integral_lifts={integral_lifts}, "
            f"denominator_classes={sorted(denominator_histogram.items())}"
        )
        assert tested == 3600
        assert integral_lifts == 0

    print(f"evaluation_matrix_determinant={determinant}")
    print(
        "PASS: no componentwise root-of-unity twist of either pure target "
        "has an integral lift in Z[C15]."
    )


if __name__ == "__main__":
    main()
