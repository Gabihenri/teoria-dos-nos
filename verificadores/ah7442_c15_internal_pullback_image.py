#!/usr/bin/env python3
"""Exact finite-field check of the AH.7.441-C15 subgroup in the Milnor pullback."""
from itertools import product


def trim(a):
    a = list(a)
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def field(modulus, prime):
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

    zero = tuple([0] * degree)
    one = tuple([1] + [0] * (degree - 1))

    def add(a, b):
        return reduce([
            (a[i] if i < len(a) else 0)
            + (b[i] if i < len(b) else 0)
            for i in range(degree)
        ])

    def neg(a):
        return reduce([-x for x in a])

    def mul(a, b):
        result = [0] * (2 * degree - 1)
        for i, x in enumerate(a):
            for j, y in enumerate(b):
                result[i + j] += x * y
        return reduce(result)

    def power(a, n):
        result = one
        while n:
            if n & 1:
                result = mul(result, a)
            a = mul(a, a)
            n >>= 1
        return result

    def inverse(a):
        if a == zero:
            raise ZeroDivisionError
        return power(a, prime ** degree - 2)

    return reduce, add, neg, mul, power, inverse, zero, one


def main():
    # D = F_5[s]/(s^2+s+1)
    _, add25, _, mul25, pow25, inv25, zero25, one25 = field(
        (1, 1, 1), 5
    )
    s = (0, 1)
    s2 = pow25(s, 2)
    assert pow25(s, 3) == one25 and s != one25
    eta2_25 = add25((2,), add25(s, inv25(s)))
    eta4_25 = mul25(
        add25(add25(add25(one25, s), s2), pow25(s, 3)),
        add25(add25(add25(one25, inv25(s)), inv25(s2)), inv25(pow25(s, 3))),
    )
    u5_25 = add25(
        one25,
        add25(pow25(s, 3), inv25(pow25(s, 3))),
    )
    assert eta2_25 == one25
    assert eta4_25 == one25
    assert u5_25 == (3, 0)

    # C0's F_81 factor = F_3[x]/Phi_5(x), y=1+x.
    _, add81, _, mul81, pow81, inv81, zero81, one81 = field(
        (1, 1, 1, 1, 1), 3
    )
    x = (0, 1, 0, 0)
    y = add81(one81, x)
    eta2_81 = add81((2, 0, 0, 0), add81(x, pow81(x, 4)))
    geom4 = one81
    inverse_geom4 = one81
    for j in range(1, 4):
        geom4 = add81(geom4, pow81(x, j))
        inverse_geom4 = add81(inverse_geom4, pow81(x, (-j) % 5))
    eta4_81 = mul81(geom4, inverse_geom4)
    u5_81 = add81(one81, add81(pow81(x, 2), pow81(x, 3)))
    assert pow81(y, 40) == one81
    assert all(pow81(y, d) != one81 for d in (1, 2, 4, 5, 8, 10, 20))
    assert eta2_81 == pow81(y, 10)
    assert eta4_81 == one81
    assert u5_81 == pow81(y, 15)

    # For c+2a == 0 mod 8, the canonical unit
    # V=(-1)^a eta2^a eta4^b u5^c is 1 in D and in F81.
    for a, c in product(range(4), range(8)):
        if (c + 2 * a) % 8:
            continue
        sign25 = (4 if a % 2 else 1)
        d_value = mul25((sign25,), pow25(u5_25, c))
        assert d_value == one25
        exponent81 = 20 * a + 10 * a + 15 * c
        assert exponent81 % 40 == 0
        assert mul81(
            pow81((2, 0, 0, 0), a),
            mul81(pow81(eta2_81, a), pow81(u5_81, c)),
        ) == one81

    # The root part maps to H_mu={(epsilon,epsilon*x^k)}.
    image = {
        (epsilon, mul81((epsilon % 3, 0, 0, 0), pow81(x, k)))
        for epsilon in (1, -1)
        for k in range(15)
    }
    assert len(image) == 10
    generated = {
        (epsilon, mul81((epsilon % 3, 0, 0, 0), pow81(x, k)))
        for epsilon in (1, -1)
        for k in range(5)
    }
    assert image == generated
    # A already maps -1 and t to (-1,-1) and (1,x), respectively.
    assert len({pow81(x, k) for k in range(5)}) == 5

    print("D=F25: eta2=eta4=1, u5=3 (order 4)")
    print("F81: eta2=y^10, eta4=1, u5=y^15; ord(y)=40")
    print("for c+2a=0 mod 8: V=(-1)^a eta2^a eta4^b u5^c maps to 1 in D and F81")
    print("root-twisted subgroup image in C0: H_mu=<(-1,-1),(1,x)>")
    print("order(H_mu)=10; already contained in image from A")
    print("PASS: AH.7.441-C15 subgroup contributes no enlargement to im(Delta).")


if __name__ == "__main__":
    main()
