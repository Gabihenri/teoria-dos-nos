#!/usr/bin/env python3
"""Exact mixed-unit lift lattice for the normalized C15 cyclotomic tuple."""
from fractions import Fraction
from itertools import product

DS = (1, 3, 5, 15)
PHI = {
    1: (-1, 1),
    3: (1, 1, 1),
    5: (1, 1, 1, 1, 1),
    15: (1, -1, 0, 1, -1, 1, 0, -1, 1),
}


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def rem(a, modulus):
    a = list(a) + [0] * max(0, len(modulus) - len(a))
    a = trim(a)
    degree = len(modulus) - 1
    while len(a) > degree:
        coefficient = a[-1]
        shift = len(a) - len(modulus)
        if coefficient:
            for j in range(degree):
                a[shift + j] -= coefficient * modulus[j]
        a.pop()
    return a + [0] * (degree - len(a))


def mul_mod(a, b, modulus):
    product_poly = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            product_poly[i + j] += x * y
    return rem(product_poly, modulus)


def power_mod(a, exponent, modulus, inverse_base=None):
    if exponent < 0:
        if inverse_base is None:
            raise ValueError("negative power requires an exact inverse")
        a, exponent = inverse_base, -exponent
    result = [1]
    for _ in range(exponent):
        result = mul_mod(result, a, modulus)
    return result


def invert_matrix(matrix):
    n = len(matrix)
    augmented = [
        [Fraction(x) for x in row]
        + [Fraction(int(i == j)) for j in range(n)]
        for i, row in enumerate(matrix)
    ]
    for column in range(n):
        pivot = next(
            (row for row in range(column, n) if augmented[row][column]),
            None,
        )
        if pivot is None:
            raise ArithmeticError("singular evaluation matrix")
        augmented[column], augmented[pivot] = (
            augmented[pivot], augmented[column]
        )
        divisor = augmented[column][column]
        augmented[column] = [x / divisor for x in augmented[column]]
        for row in range(n):
            if row == column:
                continue
            factor = augmented[row][column]
            if factor:
                augmented[row] = [
                    x - factor * y
                    for x, y in zip(augmented[row], augmented[column])
                ]
    return [row[n:] for row in augmented]


def determinant_bareiss(matrix):
    a = [list(map(int, row)) for row in matrix]
    n = len(a)
    sign, previous = 1, 1
    for k in range(n - 1):
        if a[k][k] == 0:
            pivot = next((r for r in range(k + 1, n) if a[r][k]), None)
            if pivot is None:
                return 0
            a[k], a[pivot] = a[pivot], a[k]
            sign *= -1
        p = a[k][k]
        for i in range(k + 1, n):
            for j in range(k + 1, n):
                numerator = a[i][j] * p - a[i][k] * a[k][j]
                assert numerator % previous == 0
                a[i][j] = numerator // previous
        for i in range(k + 1, n):
            a[i][k] = 0
        previous = p
    return sign * a[-1][-1]


def cyclic_product(a, b):
    result = [0] * 15
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[(i + j) % 15] += x * y
    return result


def main():
    columns = []
    for j in range(15):
        column = []
        monomial = [0] * j + [1]
        for d in DS:
            column.extend(rem(monomial, PHI[d]))
        columns.append(column)
    matrix = [
        [columns[j][i] for j in range(15)]
        for i in range(15)
    ]
    determinant = determinant_bareiss(matrix)
    assert determinant == 30375
    inverse = invert_matrix(matrix)

    eta2 = [2, 1] + [0] * 12 + [1]
    u5 = [1, 0, 0, 1] + [0] * 8 + [1]
    eta2_inverse = [4, -8, 9, -6, 2, 3, -5, 3]
    u5_inverse = [0, 0, -1, 1, 0, 0, 0, -1]

    def lift(a, c):
        target15 = mul_mod(
            power_mod(eta2, a, PHI[15], eta2_inverse),
            power_mod(u5, c, PHI[15], u5_inverse),
            PHI[15],
        )
        target = [1] + [1, 0] + [1, 0, 0, 0] + target15
        coefficients = [
            sum(
                (inverse[i][j] * target[j] for j in range(15)),
                Fraction(0),
            )
            for i in range(15)
        ]
        if any(x.denominator != 1 for x in coefficients):
            return None
        return [int(x) for x in coefficients]

    residues = []
    for a, c in product(range(4), range(8)):
        if lift(a, c) is not None:
            residues.append((a, c))
    assert residues == [(0, 0), (2, 4)]

    unit_pairs = (
        ((4, 0), (-4, 0), "eta2^4"),
        ((0, 8), (0, -8), "u5^8"),
        ((2, 4), (-2, -4), "eta2^2*u5^4"),
    )
    for (a, c), (ai, ci), label in unit_pairs:
        value = lift(a, c)
        inverse_value = lift(ai, ci)
        assert value is not None and inverse_value is not None
        assert cyclic_product(value, inverse_value) == [1] + [0] * 14
        print(f"{label}: integral lift and integral inverse verified")

    print("evaluation_matrix_determinant=", determinant)
    print("residue_lattice_representatives=", residues)
    print("index_in_Z2=16")
    print("basis_in_(a,c)=((4,0),(2,4))")
    print("mixed_lift_coefficients=", lift(2, 4))
    print("PASS: normalized lift lattice is exactly <(4,0),(2,4)>.")


if __name__ == "__main__":
    main()
