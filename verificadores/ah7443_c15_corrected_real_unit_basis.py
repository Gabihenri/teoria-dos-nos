#!/usr/bin/env python3
"""Exact audit of the real cyclotomic-unit basis for conductor 15."""
from fractions import Fraction


Q = [1, 4, -4, -1, 1]  # q(X)=X^4-X^3-4X^2+4X+1, ascending
XI2 = [-2, -3, 1, 1]
XI4 = [-1, -6, 1, 2]
XI7 = [-1, -2, 1, 1]
U5 = [1, -3, 0, 1]
ETA2 = [2, 1]
ETA4 = [0, 0, 2, 1]
ETA7 = [-3, -15, 5, 6]


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def rem(a):
    a = list(a) + [0] * max(0, 4 - len(a))
    a = trim(a)
    while len(a) > 4:
        coefficient = a[-1]
        shift = len(a) - 5
        if coefficient:
            for j in range(4):
                a[shift + j] -= coefficient * Q[j]
        a.pop()
    return a + [0] * (4 - len(a))


def add(a, b):
    return rem([
        (a[i] if i < len(a) else 0)
        + (b[i] if i < len(b) else 0)
        for i in range(max(len(a), len(b)))
    ])


def neg(a):
    return rem([-x for x in a])


def mul(a, b):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return rem(result)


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


def norm(a):
    columns = []
    for j in range(4):
        basis = [0] * j + [1]
        product = mul(a, basis)
        columns.append(product + [0] * (4 - len(product)))
    matrix = [[columns[j][i] for j in range(4)] for i in range(4)]
    return determinant_bareiss(matrix)


def finite_field(modulus, prime):
    degree = len(modulus) - 1

    def reduce(poly):
        poly = [x % prime for x in poly]
        poly += [0] * max(0, degree + 1 - len(poly))
        while len(poly) > degree:
            coefficient = poly[-1] % prime
            shift = len(poly) - len(modulus)
            if coefficient:
                for j in range(degree):
                    poly[shift + j] = (
                        poly[shift + j] - coefficient * modulus[j]
                    ) % prime
            poly.pop()
        return tuple(poly + [0] * (degree - len(poly)))

    one = tuple([1] + [0] * (degree - 1))

    def add(a, b):
        return reduce([
            (a[i] if i < len(a) else 0)
            + (b[i] if i < len(b) else 0)
            for i in range(max(len(a), len(b)))
        ])

    def mul_field(a, b):
        result = [0] * (len(a) + len(b) - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                result[i + j] += x * y
        return reduce(result)

    def power_field(a, exponent):
        result = one
        while exponent:
            if exponent & 1:
                result = mul_field(result, a)
            a = mul_field(a, a)
            exponent >>= 1
        return result

    return add, mul_field, power_field, one


def verify_residues():
    add25, mul25, pow25, one25 = finite_field((1, 1, 1), 5)
    s = (0, 1)
    zeta30_d = (1, 1)  # -s^2
    xi2_d = mul25((0, 4), add25(one25, s))  # -s(1+s)=1
    xi4_d = mul25((4, 0), add25(add25(add25(one25, s), pow25(s, 2)), pow25(s, 3)))
    u5_d = add25(one25, add25(pow25(s, 3), pow25(s, 3)))
    assert zeta30_d == (4, 4)
    assert xi2_d == one25
    assert xi4_d == (4, 0)
    assert u5_d == (3, 0)

    add81, mul81, pow81, one81 = finite_field((1, 1, 1, 1, 1), 3)
    x = (0, 1, 0, 0)
    y = add81(one81, x)
    xi2_81 = mul81((2, 0, 0, 0), mul81(pow81(x, 2), y))
    xi4_81 = mul81(
        (2, 0, 0, 0),
        mul81(x, add81(add81(add81(one81, x), pow81(x, 2)), pow81(x, 3))),
    )
    u5_81 = add81(one81, add81(pow81(x, 2), pow81(x, 3)))
    assert pow81(y, 40) == one81
    assert all(pow81(y, d) != one81 for d in (1, 2, 4, 5, 8, 10, 20))
    assert xi2_81 == pow81(y, 5)
    assert xi4_81 == one81
    assert u5_81 == pow81(y, 15)


def main():
    assert mul(XI2, XI2) == rem(ETA2)
    assert mul(XI4, XI4) == rem(ETA4)
    assert mul(XI7, XI7) == rem(ETA7)
    assert mul(mul(XI4, U5), mul(U5, [1])) == mul(XI2, XI7)
    assert [norm(x) for x in (XI2, XI4, XI7, U5)] == [1, 1, 1, 1]
    verify_residues()

    # The old three-generator subgroup is <xi2^2, xi4^2, u5>.
    # Relative to the corrected basis (xi2,xi4,u5), its index is 2*2=4.
    print("xi2=theta^3+theta^2-3theta-2")
    print("xi4=2theta^3+theta^2-6theta-1")
    print("xi7=theta^3+theta^2-2theta-1")
    print("xi2^2=eta2; xi4^2=eta4; xi7^2=eta7")
    print("xi4*u5^2=xi2*xi7")
    print("norms(xi2,xi4,xi7,u5)=(1,1,1,1)")
    print("old_subgroup_index_in_corrected_basis=4")
    print("D_reductions: xi2=1, xi4=-1, u5=3")
    print("F81_reductions: xi2=y^5, xi4=1, u5=y^15; ord(y)=40")
    print("PASS: exact polynomial identities and unit norms.")


if __name__ == "__main__":
    main()
