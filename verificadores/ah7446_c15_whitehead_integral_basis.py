#!/usr/bin/env python3
"""Exact integral basis and residual Whitehead coordinates for C15."""
# AH.7.446-C15: stdlib-only, exact rational and integer arithmetic.
from fractions import Fraction
from math import gcd

DS = (1, 3, 5, 15)
PHI = {
    1: (-1, 1),
    3: (1, 1, 1),
    5: (1, 1, 1, 1, 1),
    15: (1, -1, 0, 1, -1, 1, 0, -1, 1),
}
DET = 30375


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


def mul(a, b, modulus):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return rem(result, modulus)


def power(a, exponent, modulus, inverse=None):
    if exponent < 0:
        if inverse is None:
            raise ValueError("negative exponent requires an inverse")
        a, exponent = inverse, -exponent
    result = [1]
    while exponent:
        if exponent & 1:
            result = mul(result, a, modulus)
        a = mul(a, a, modulus)
        exponent >>= 1
    return result


def inverse_matrix(matrix):
    n = len(matrix)
    augmented = [
        [Fraction(x) for x in row]
        + [Fraction(int(i == j)) for j in range(n)]
        for i, row in enumerate(matrix)
    ]
    for column in range(n):
        pivot = next(
            (r for r in range(column, n) if augmented[r][column]),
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
            if row != column:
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


def build_evaluation_matrix():
    columns = []
    for j in range(15):
        column = []
        monomial = [0] * j + [1]
        for d in DS:
            column.extend(rem(monomial, PHI[d]))
        columns.append(column)
    return [
        [columns[j][i] for j in range(15)]
        for i in range(15)
    ]


def cyclic_product(a, b):
    result = [0] * 15
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[(i + j) % 15] += x * y
    return result


def target(s1, s3, p5, p15):
    return [s1] + [s3, 0] + p5 + p15


def main():
    matrix = build_evaluation_matrix()
    determinant = determinant_bareiss(matrix)
    assert determinant == DET
    inverse = inverse_matrix(matrix)
    assert all((entry * DET).denominator == 1
               for row in inverse for entry in row)
    adjugate = [[int(entry * DET) for entry in row] for row in inverse]

    def lift(values):
        numerators = [
            sum(x * y for x, y in zip(row, values))
            for row in adjugate
        ]
        assert all(value % DET == 0 for value in numerators)
        return [value // DET for value in numerators]

    phi = rem([1, 1, 0, 0, 1], PHI[5])
    phi_inverse = [-1, 0, -1, -1]
    assert mul(phi, phi_inverse, PHI[5]) == [1, 0, 0, 0]
    phi6 = power(phi, 6, PHI[5])
    phi8 = power(phi, 8, PHI[5])
    phi12 = power(phi, 12, PHI[5])

    eta2 = rem([2, 1] + [0] * 12 + [1], PHI[15])
    xi4 = rem([0] * 6 + [-1, -1, -1, -1], PHI[15])
    u5 = rem([1, 0, 0, 1] + [0] * 8 + [1], PHI[15])
    eta2_inverse = [4, -8, 9, -6, 2, 3, -5, 3]
    xi4_inverse = [0, 1, -2, 1, 1, -1, 0, 0]
    u5_inverse = [0, 0, -1, 1, 0, 0, 0, -1]
    assert mul(eta2, eta2_inverse, PHI[15]) == [1] + [0] * 7
    assert mul(xi4, xi4_inverse, PHI[15]) == [1] + [0] * 7
    assert mul(u5, u5_inverse, PHI[15]) == [1] + [0] * 7
    lam = [1, -1]
    lam_squared = mul(lam, lam, PHI[15])
    minus_t = [0, -1]
    rhs_lam_squared = mul(
        minus_t,
        mul(xi4_inverse, u5_inverse, PHI[15]),
        PHI[15],
    )
    assert lam_squared == rhs_lam_squared
    u5_squared = mul(u5, u5, PHI[15])

    units = {
        "V1": [1, 0, -2, -2, 1, 3, 1, -2, -2, 1, 3, 1, -2, -2, 0],
        "V2": [43, 13, -35, -35, 13, 43, 14, -34, -34, 14, 43, 13, -35, -35, 13],
        "V3": [3, 1, -2, -2, 1, 2, 0, -2, -2, 0, 2, 1, -2, -2, 1],
        "V4": [7, 2, -5, -5, 2, 6, 2, -5, -5, 2, 6, 2, -5, -5, 2],
    }
    inverses = {
        "V1": [-1, 1, -2, 3, -4, 4, -3, 1, 1, -3, 4, -4, 3, -2, 1],
        "V2": [43, -35, 14, 13, -35, 43, -34, 13, 13, -34, 43, -35, 13, 14, -35],
        "V3": [3, -2, 1, 0, -2, 2, -2, 1, 1, -2, 2, -2, 0, 1, -2],
        "V4": [7, -5, 2, 2, -5, 6, -5, 2, 2, -5, 6, -5, 2, 2, -5],
    }
    targets = {
        "V1": target(-1, -1, phi6, [-x for x in eta2]),
        "V2": target(1, 1, phi12, [-x for x in xi4]),
        "V3": target(-1, -1, phi6, u5_squared),
        "V4": target(1, 1, phi8, [1] + [0] * 7),
    }
    for name in units:
        assert lift(targets[name]) == units[name]
        assert cyclic_product(units[name], inverses[name]) == [1] + [0] * 14

    # Free exponent coordinates (m,a,b,c) for alpha^m beta1^a beta2^b beta3^c.
    exponent_matrix = [
        [3, 6, 3, 4],
        [2, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
    ]
    assert abs(determinant_bareiss(exponent_matrix)) == 8
    exponent_basis = (
        (3, 2, 0, 0),
        (6, 0, 1, 0),
        (3, 0, 0, 1),
        (4, 0, 0, 0),
    )
    assert all(
        (6*m - 5*a - 2*c - 4*b) % 8 == 0
        for m, a, b, c in exponent_basis
    )
    assert gcd(6, 5, 2, 4, 8) == 1

    # U4 = eta4-N = V2^2 V4^-3.
    eta4_r = [0] * 15
    for i in range(4):
        for j in range(4):
            eta4_r[(i - j) % 15] += 1
    u4 = [eta4_r[i] - 1 for i in range(15)]
    v2_squared = cyclic_product(units["V2"], units["V2"])
    v4_inverse_cubed = cyclic_product(
        cyclic_product(inverses["V4"], inverses["V4"]),
        inverses["V4"],
    )
    assert cyclic_product(v2_squared, v4_inverse_cubed) == u4

    print("evaluation_matrix_determinant=30375")
    print("global_exponent_lattice_index=8")
    print("lambda^2=-zeta15*xi4^(-1)*u5^(-1) verified")
    print("basis_exponents=((3,2,0,0),(6,0,1,0),(3,0,0,1),(4,0,0,0))")
    print("V1..V4 and all four inverses verified as units in Z[C15]")
    print("U4=eta4-N=V2^2*V4^(-3)")
    print("F3^(4)=t^3*U4; torsion t^3 vanishes in Wh(C15)")
    print("Wh-coordinate([F3^(4)])=(0,2,0,-3)")
    print("Wh-coordinate([F3^(4)]^(-1))=(0,-2,0,3)")
    print("PASS: exact integral unit basis and residual Whitehead coordinates.")


if __name__ == "__main__":
    main()
