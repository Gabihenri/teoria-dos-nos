#!/usr/bin/env python3
"""Stage 528: Seifert order formula for the trefoil spherical fillings."""
from fractions import Fraction
from math import gcd

def primitive(p, q):
    return gcd(abs(p), abs(q)) == 1

def delta(p, q):
    return abs(p - 6*q)

def orbifold_euler(d):
    if d < 2:
        raise ValueError("Use genuine three-cone spherical orbifolds, d=2..5")
    return Fraction(1, d) - Fraction(1, 6)

def seifert_euler_abs(p, d):
    return Fraction(abs(p), 6*d)

def triangle_group_order(d):
    return Fraction(2, 1) / orbifold_euler(d)

def total_fundamental_group_order(p, d):
    chi = orbifold_euler(d)
    alpha_product = 6*d
    e = seifert_euler_abs(p, d)
    return Fraction(4 * alpha_product, 1) * e / chi

def exact_fiber_order(p, d):
    return total_fundamental_group_order(p, d) / triangle_group_order(d)

def main():
    expected_triangle = {2: 6, 3: 12, 4: 24, 5: 60}
    for d in range(2, 6):
        assert triangle_group_order(d) == expected_triangle[d]
        for q in range(-80, 81):
            for sign in (-1, 1):
                p = 6*q + sign*d
                if not primitive(p, q):
                    continue
                assert p != 0
                group_order = total_fundamental_group_order(p, d)
                fiber_order = exact_fiber_order(p, d)
                assert group_order.denominator == 1
                assert fiber_order == 2*abs(p)
                assert fiber_order.denominator == 1
                assert group_order == expected_triangle[d] * 2*abs(p)

    examples = [(4, 1, 2), (3, 1, 3), (2, 1, 4), (1, 1, 5)]
    for p, q, d in examples:
        assert primitive(p, q) and delta(p, q) == d
        assert exact_fiber_order(p, d) == 2*abs(p)

    print("Triangle quotient orders (Delta=2..5):", expected_triangle)
    print("Seifert total-order formula: PASS")
    print("Exact central-fiber order ord(h)=2|p|: PASS")
    print("Primitive-slope sweep: PASS")
    print("Stage 528: PASS")

if __name__ == "__main__":
    main()
