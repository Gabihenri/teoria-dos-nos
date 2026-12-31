#!/usr/bin/env python3
"""Exact C15 Whitehead action of t -> t^4 and torsion cocycle checks."""
# AH.7.449-C15: exact polynomial and integer verification.

PHI15 = (1, -1, 0, 1, -1, 1, 0, -1, 1)


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def rem(a, modulus=PHI15):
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


def mul(a, b, modulus=PHI15):
    result = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[i + j] += x * y
    return rem(result, modulus)


def cyclic_product(a, b):
    result = [0] * 15
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            result[(i + j) % 15] += x * y
    return result


def cyclic_power(a, exponent):
    if exponent < 0:
        raise ValueError("use the listed inverse for negative powers")
    result = [1] + [0] * 14
    for _ in range(exponent):
        result = cyclic_product(result, a)
    return result


def automorphism(poly, exponent):
    result = [0] * 15
    for i, coefficient in enumerate(poly):
        result[(i * exponent) % 15] += coefficient
    return result


def mat_vec(matrix, vector):
    return [
        sum(a * b for a, b in zip(row, vector))
        for row in matrix
    ]


def main():
    xi2 = [0] * 7 + [-1, -1]
    xi4 = [0] * 6 + [-1, -1, -1, -1]
    u5 = [1, 0, 0, 1] + [0] * 8 + [1]
    xi2_inverse = [1, -2, 2, -1, 0, 1, -1, 0]
    xi4_inverse = [0, 1, -2, 1, 1, -1, 0, 0]
    u5_inverse = [0, 0, -1, 1, 0, 0, 0, -1]
    u5_squared = mul(u5, u5)

    assert rem(automorphism(xi2, 4)) == rem([
        -x for x in mul(xi2_inverse, u5_squared)
    ])
    assert rem(automorphism(xi4, 4)) == rem(xi4_inverse)
    assert rem(automorphism(u5, 4)) == rem(u5)
    for real_unit in (xi2, xi4, u5):
        assert rem(automorphism(real_unit, 14)) == rem(real_unit)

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
    for name in units:
        assert cyclic_product(units[name], inverses[name]) == [1] + [0] * 14
        assert automorphism(units[name], 14) == units[name]

    expected_images = {
        "V1": cyclic_product(
            inverses["V1"], cyclic_power(units["V3"], 2)
        ),
        "V2": cyclic_product(
            inverses["V2"], cyclic_power(units["V4"], 3)
        ),
        "V3": units["V3"],
        "V4": units["V4"],
    }
    for name in units:
        assert automorphism(units[name], 4) == expected_images[name]

    action = [
        [-1, 0, 0, 0],
        [0, -1, 0, 0],
        [2, 0, 1, 0],
        [0, 3, 0, 1],
    ]
    identity = [
        [1, 0, 0, 0],
        [0, 1, 0, 0],
        [0, 0, 1, 0],
        [0, 0, 0, 1],
    ]
    assert [
        [sum(action[i][k] * action[k][j] for k in range(4))
         for j in range(4)]
        for i in range(4)
    ] == identity

    tau = [0, -2, 0, 3]
    assert mat_vec(action, tau) == [0, 2, 0, -3]
    assert mat_vec(action, tau) == [-x for x in tau]

    group = (1, 4, 11, 14)
    torsion = {
        1: [0, 0, 0, 0],
        4: [0, -2, 0, 3],
        11: [0, -2, 0, 3],
        14: [0, 0, 0, 0],
    }
    actions = {1: identity, 4: action, 11: action, 14: identity}
    for g in group:
        for h in group:
            product = (g * h) % 15
            rhs = [
                x + y
                for x, y in zip(
                    torsion[g],
                    mat_vec(actions[g], torsion[h]),
                )
            ]
            assert rhs == torsion[product], (g, h, product, rhs)

    print("sigma_4(V1)=V1^(-1)*V3^2")
    print("sigma_4(V2)=V2^(-1)*V4^3")
    print("sigma_4(V3)=V3; sigma_4(V4)=V4")
    print("sigma_14(Vi)=Vi for all i")
    print("M4=[[-1,0,0,0],[0,-1,0,0],[2,0,1,0],[0,3,0,1]]")
    print("M4^2=I; eigenvalues (-1,-1,1,1)")
    print("M4*tau4=-tau4 for tau4=(0,-2,0,3)")
    print("all 16 crossed-cocycle identities on {1,4,11,14} verified")
    print("PASS: exact automorphism action and Whitehead torsion cocycle.")


if __name__ == "__main__":
    main()
