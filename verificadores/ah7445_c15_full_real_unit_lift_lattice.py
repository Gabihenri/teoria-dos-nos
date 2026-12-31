#!/usr/bin/env python3
"""Exact lift lattice for the corrected real-unit basis at conductor 15."""
from fractions import Fraction
from itertools import product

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


def build_adjugate():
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
    inverse = inverse_matrix(matrix)
    assert all((entry * DET).denominator == 1
               for row in inverse for entry in row)
    return [[int(entry * DET) for entry in row] for row in inverse]


ADJ = build_adjugate()


def lift_if_integral(target):
    numerators = [
        sum(x * y for x, y in zip(row, target))
        for row in ADJ
    ]
    if any(value % DET for value in numerators):
        return None
    return [value // DET for value in numerators]


def cyclic_product(a, b):
    result = [0] * 15
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[(i + j) % 15] += x * y
    return result


# xi_2 = -t^7-t^8; xi_4 = -t^6(1+t+t^2+t^3);
# u_5 = 1+t^3+t^12 in Q[t]/Phi_15.
XI2 = [0] * 7 + [-1, -1]
XI4 = [0] * 6 + [-1, -1, -1, -1]
U5 = [1, 0, 0, 1] + [0] * 8 + [1]
XI2_INV = [1, -2, 2, -1, 0, 1, -1, 0]
XI4_INV = [0, 1, -2, 1, 1, -1, 0, 0]
U5_INV = [0, 0, -1, 1, 0, 0, 0, -1]
for value, inverse in ((XI2, XI2_INV), (XI4, XI4_INV), (U5, U5_INV)):
    assert mul(value, inverse, PHI[15]) == [1] + [0] * 7

ROOTS = {
    d: [
        (sign, exponent, rem([0] * exponent + [sign], PHI[d]))
        for sign in (1, -1)
        for exponent in range(d)
    ]
    for d in DS
}


def canonical_lift(a, b, c, powers2, powers4, powers5):
    sign = (-1) ** (a // 2 + b)
    target15 = mul(
        mul(powers2[a], powers4[b], PHI[15]),
        power(U5, c, PHI[15], U5_INV),
        PHI[15],
    )
    target = [1] + [1, 0] + [1, 0, 0, 0] + [
        sign * value for value in target15
    ]
    polynomial = lift_if_integral(target)
    assert polynomial is not None

    inverse15 = mul(
        mul(
            power(XI2, -a, PHI[15], XI2_INV),
            power(XI4, -b, PHI[15], XI4_INV),
            PHI[15],
        ),
        power(U5, -c, PHI[15], U5_INV),
        PHI[15],
    )
    inverse_target = [1] + [1, 0] + [1, 0, 0, 0] + [
        sign * value for value in inverse15
    ]
    inverse_polynomial = lift_if_integral(inverse_target)
    assert inverse_polynomial is not None
    assert cyclic_product(polynomial, inverse_polynomial) == [1] + [0] * 14
    return polynomial, inverse_polynomial


def main():
    powers2 = [
        power(XI2, a, PHI[15], XI2_INV) for a in range(8)
    ]
    powers4 = [
        power(XI4, b, PHI[15], XI4_INV) for b in range(2)
    ]
    powers5 = [
        power(U5, c, PHI[15], U5_INV) for c in range(8)
    ]

    successes = {}
    total = 0
    for a, b, c in product(range(8), range(2), range(8)):
        base = mul(
            mul(powers2[a], powers4[b], PHI[15]),
            powers5[c],
            PHI[15],
        )
        valid_twists = []
        for twist in product(*(ROOTS[d] for d in DS)):
            target = (
                twist[0][2] + twist[1][2] + twist[2][2]
                + mul(twist[3][2], base, PHI[15])
            )
            total += 1
            if lift_if_integral(target) is not None:
                valid_twists.append(tuple(
                    (sign, exponent)
                    for sign, exponent, _ in twist
                ))
        if valid_twists:
            successes[(a, b, c)] = valid_twists

    expected_residues = {
        (a, b, c)
        for a in range(8)
        for b in range(2)
        for c in range(8)
        if a % 2 == 0 and (c + a - 4 * b) % 8 == 0
    }
    assert total == 460800
    assert len(expected_residues) == 8
    assert set(successes) == expected_residues

    for (a, b, c), twists in successes.items():
        assert len(twists) == 30
        expected_twists = {
            (
                (sign, 0),
                (sign, k % 3),
                (sign, k % 5),
                (sign * (-1) ** (a // 2 + b), k),
            )
            for sign in (1, -1)
            for k in range(15)
        }
        assert set(twists) == expected_twists

    g1 = canonical_lift(2, 0, -2, powers2, powers4, powers5)
    g2 = canonical_lift(0, 1, 4, powers2, powers4, powers5)
    g3 = canonical_lift(0, 0, 8, powers2, powers4, powers5)

    # The old U4 lift is g2^2/g3, matching eta4-N in Z[C15].
    old_u4 = [3, 2, 1, 0, -1, -1, -1, -1, -1, -1, -1, -1, 0, 1, 2]
    assert cyclic_product(
        cyclic_product(g2[0], g2[0]), g3[1]
    ) == old_u4

    print("evaluation_determinant=30375")
    print("componentwise_root_twisted_targets=460800")
    print("admissible_residues=8")
    print("condition: a even and c+a-4*b == 0 (mod 8)")
    print("root_twists_per_residue=30")
    print("twist_sign_in_Phi15=(-1)^(a/2+b); powers are diagonal t^k")
    print("basis=((2,0,-2),(0,1,4),(0,0,8)); index=16")
    print("old_eta_lattice_has_index_2_in_corrected_lift_lattice")
    print("g1=(-xi2^2*u5^(-2)), g2=(-xi4*u5^4), g3=(u5^8): unit lifts and inverses verified")
    print("g2^2/g3=U4=eta4-N verified")
    print("PASS: exact root-twisted lift lattice in the corrected real-unit basis.")


if __name__ == "__main__":
    main()
