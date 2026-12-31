#!/usr/bin/env python3
"""Exact root-twisted mixed-unit lift lattice for C15; stdlib only."""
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
    for _ in range(exponent):
        result = mul(result, a, modulus)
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


def cyclic_product(a, b):
    result = [0] * 15
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[(i + j) % 15] += x * y
    return result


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
ETA2 = [2, 1] + [0] * 12 + [1]
U5 = [1, 0, 0, 1] + [0] * 8 + [1]
ETA2_INV = [4, -8, 9, -6, 2, 3, -5, 3]
U5_INV = [0, 0, -1, 1, 0, 0, 0, -1]
ROOTS = {
    d: [
        (sign, exponent, rem([0] * exponent + [sign], PHI[d]))
        for sign in (1, -1)
        for exponent in range(d)
    ]
    for d in DS
}


def lift_if_integral(target):
    numerators = [
        sum(x * y for x, y in zip(row, target))
        for row in ADJ
    ]
    if any(value % DET for value in numerators):
        return None
    return [value // DET for value in numerators]


def main():
    powers_eta2 = [
        power(ETA2, a, PHI[15], ETA2_INV) for a in range(4)
    ]
    powers_u5 = [
        power(U5, c, PHI[15], U5_INV) for c in range(8)
    ]
    successes = {}
    total = 0

    for a, c in product(range(4), range(8)):
        base = mul(powers_eta2[a], powers_u5[c], PHI[15])
        good = []
        for twist in product(*(ROOTS[d] for d in DS)):
            target = (
                twist[0][2] + twist[1][2] + twist[2][2]
                + mul(twist[3][2], base, PHI[15])
            )
            total += 1
            if lift_if_integral(target) is not None:
                good.append(tuple((sign, exponent)
                                  for sign, exponent, _ in twist))
        if good:
            successes[(a, c)] = good

    admissible = {(0, 0), (1, 6), (2, 4), (3, 2)}
    assert total == 115200
    assert set(successes) == admissible

    for (a, c), twists in successes.items():
        assert len(twists) == 30
        expected = set()
        for sign in (1, -1):
            for k in range(15):
                expected.add((
                    (sign, 0),
                    (sign, k % 3),
                    (sign, k % 5),
                    (sign * (-1 if a % 2 else 1), k),
                ))
        assert set(twists) == expected

    # Canonical representatives: no twist for even a; a sign change
    # in the Phi_15 component for odd a. Verify inverses in Z[C15].
    canonical = (
        (0, 0, 1,
         [1] + [0] * 14, [1] + [0] * 14),
        (1, 6, -1,
         [-13, -8, -2, -4, -3, 7, 11, 6, 6, 11, 7, -3, -4, -2, -8],
         [-55, 53, -50, 45, -36, 28, -17, 5, 5, -17, 28, -36, 45, -50, 53]),
        (2, 4, 1,
         [17, 12, 6, 5, 1, -8, -13, -11, -11, -13, -8, 1, 5, 6, 12],
         [479, -468, 437, -387, 320, -239, 148, -50, -50, 148, -239, 320, -387, 437, -468]),
        (3, 2, -1,
         [-23, -19, -11, -5, 2, 12, 17, 16, 16, 17, 12, 2, -5, -11, -19],
         [-4181, 4090, -3820, 3383, -2798, 2091, -1292, 437, 437, -1292, 2091, -2798, 3383, -3820, 4090]),
    )
    for a, c, sign15, polynomial, inverse_polynomial in canonical:
        target15 = mul(powers_eta2[a], powers_u5[c], PHI[15])
        target15 = [sign15 * x for x in target15]
        target = [1] + [1, 0] + [1, 0, 0, 0] + target15
        assert lift_if_integral(target) == polynomial
        inverse_target15 = mul(
            power(ETA2, -a, PHI[15], ETA2_INV),
            power(U5, -c, PHI[15], U5_INV),
            PHI[15],
        )
        inverse_target15 = [sign15 * x for x in inverse_target15]
        inverse_target = [1] + [1, 0] + [1, 0, 0, 0] + inverse_target15
        assert lift_if_integral(inverse_target) == inverse_polynomial
        assert cyclic_product(polynomial, inverse_polynomial) == [1] + [0] * 14

    print("evaluation_determinant=30375")
    print("componentwise_twists_tested=115200")
    print("admissible_(a,c)_residues=[(0,0),(1,6),(2,4),(3,2)]")
    print("twists_per_admissible_residue=30")
    print("all_twists_have_shape=(epsilon,epsilon,epsilon,epsilon*(-1)^a) "
          "times diagonal t^k, k mod 15")
    print("root_twisted_lattice_condition=c+2*a == 0 (mod 8)")
    print("basis_in_(a,c)=((1,6),(0,8)); index=8")
    print("basis_in_(a,b,c)=((1,0,6),(0,1,0),(0,0,8)); index=8")
    print("canonical_lifts_and_integral_inverses_verified_for_all_four_residues")
    print("PASS: exact root-twisted mixed-unit lift classification.")


if __name__ == "__main__":
    main()
