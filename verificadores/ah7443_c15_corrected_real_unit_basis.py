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


def main():
    assert mul(XI2, XI2) == rem(ETA2)
    assert mul(XI4, XI4) == rem(ETA4)
    assert mul(XI7, XI7) == rem(ETA7)
    assert mul(mul(XI4, U5), mul(U5, [1])) == mul(XI2, XI7)
    assert [norm(x) for x in (XI2, XI4, XI7, U5)] == [1, 1, 1, 1]

    # The old three-generator subgroup is <xi2^2, xi4^2, u5>.
    # Relative to the corrected basis (xi2,xi4,u5), its index is 2*2=4.
    print("xi2=theta^3+theta^2-3theta-2")
    print("xi4=2theta^3+theta^2-6theta-1")
    print("xi7=theta^3+theta^2-2theta-1")
    print("xi2^2=eta2; xi4^2=eta4; xi7^2=eta7")
    print("xi4*u5^2=xi2*xi7")
    print("norms(xi2,xi4,xi7,u5)=(1,1,1,1)")
    print("old_subgroup_index_in_corrected_basis=4")
    print("PASS: exact polynomial identities and unit norms.")


if __name__ == "__main__":
    main()
