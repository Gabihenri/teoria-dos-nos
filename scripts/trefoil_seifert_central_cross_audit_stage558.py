#!/usr/bin/env python3
"""Stage 558: exact cross-audit of normalized Seifert and central-extension data."""
from fractions import Fraction
from math import gcd, lcm
from sympy import Matrix
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

BINARY_H1_ORDER = {2: 4, 3: 3, 4: 2, 5: 1}
BINARY_GROUP_ORDER = {2: 12, 3: 24, 4: 48, 5: 120}


def primitive(p, q):
    return gcd(abs(p), abs(q)) == 1


def normalized_data(p, q, delta, sign):
    assert p - 6*q == sign*delta
    assert delta >= 2
    r = (-sign*q) % delta
    assert 1 <= r < delta
    k1, k2 = -1, 0
    k3 = (-sign*q-r)//delta
    b_norm = -(k1+k2+k3)
    e = Fraction(b_norm, 1) - Fraction(1, 2) - Fraction(1, 3) - Fraction(r, delta)
    assert e == Fraction(sign*p, 6*delta)
    return b_norm, r, e


def abelianization_snf(p, q, delta, sign):
    R = Matrix([
        [2, 0, -1],
        [0, 3, 1],
        [-delta, -delta, -sign*q],
    ])
    D = smith_normal_form(R, domain=ZZ)
    return tuple(abs(int(D[i, i])) for i in range(3))


def gcd_all(values):
    g = 0
    for value in values:
        g = gcd(g, abs(int(value)))
    return g


def coordinate_surjectivity(delta):
    g = gcd(6, delta)
    L = lcm(6, delta)
    images = [
        (0, -L),
        (3, L//2),
        (2, L//3),
        (0, L//delta),
    ]
    minors = [
        images[i][0]*images[j][1] - images[j][0]*images[i][1]
        for i in range(4) for j in range(i+1, 4)
    ]
    assert gcd_all(minors) == 6//g
    augmented = images + [(g, 0)]
    augmented_minors = [
        augmented[i][0]*augmented[j][1] - augmented[j][0]*augmented[i][1]
        for i in range(5) for j in range(i+1, 5)
    ]
    assert gcd_all(augmented_minors) == 1


def main():
    checked = 0
    for delta in range(2, 6):
        for q in range(-120, 121):
            for sign in (-1, 1):
                p = 6*q + sign*delta
                if not primitive(p, q):
                    continue
                b_norm, r, e = normalized_data(p, q, delta, sign)
                assert gcd(r, delta) == 1
                assert abelianization_snf(p, q, delta, sign) == (1, 1, abs(p))
                assert abs(e) == Fraction(abs(p), 6*delta)

                chi = Fraction(1, delta) - Fraction(1, 6)
                triangle_order = Fraction(2, 1)/chi
                total_order = Fraction(4*6*delta)*abs(e)/chi
                assert triangle_order.denominator == 1
                assert total_order.denominator == 1
                assert total_order/triangle_order == 2*abs(p)
                assert BINARY_GROUP_ORDER[delta] == 2*int(triangle_order)

                # UCT: H^2(B;C_|p|) has order gcd(|B_ab|,|p|).
                assert gcd(BINARY_H1_ORDER[delta], abs(p)) == BINARY_H1_ORDER[delta]
                checked += 1

    for delta in range(1, 301):
        coordinate_surjectivity(delta)

    # Surgery class in the uniform coordinates is (1, s*p/g).
    for delta in range(1, 101):
        g = gcd(6, delta)
        L = lcm(6, delta)
        for q in range(-40, 41):
            for sign in (-1, 1):
                p = 6*q + sign*delta
                if not primitive(p, q):
                    continue
                v = (0, 1, -1, sign*q)
                d, a, b, c = v
                tau = (3*a + 2*b) % g if g > 1 else 0
                nu = -L*d + (L//2)*a + (L//3)*b + (L//delta)*c
                assert tau == (1 % g)
                assert nu == sign*p//g
                checked += 1

    print(f"Primitive spherical slopes audited: {checked}")
    print("Normalized Seifert invariants and rational Euler number: PASS")
    print("Abelianization Smith forms: PASS")
    print("Fiber order 2|p| and binary quotient orders: PASS")
    print("Universal-coefficient extension cohomology arithmetic: PASS")
    print("Joint cokernel-coordinate surjectivity via augmented minors: PASS")
    print("Stage 558: PASS")


if __name__ == "__main__":
    main()
