#!/usr/bin/env python3
"""Exact Laurent-polynomial check for Landvoy's P(-3,5,7) argument.

The coefficient dictionary maps exponent of A to its integer coefficient.
This verifies the specialized nonzero difference in equation (5.4) of
Landvoy (1998); it does not independently derive the Jones polynomial.
"""

from __future__ import annotations


def add_term(poly: dict[int, int], exponent: int, coefficient: int) -> None:
    poly[exponent] = poly.get(exponent, 0) + coefficient
    if poly[exponent] == 0:
        del poly[exponent]


def landvoy_difference(c: int) -> dict[int, int]:
    """Return LHS-RHS of Landvoy's equation (5.4) as a Laurent polynomial."""
    p: dict[int, int] = {}
    add_term(p, 4, 1)

    for exponent, coefficient in ((8, 2), (4, 2), (0, 1), (-4, 1)):
        add_term(p, -4 * c + exponent, coefficient)

    add_term(p, -8 * c + 8, 1)
    add_term(p, -8 * c + 4, -1)

    for exponent, coefficient in ((8, 1), (4, 2), (0, 2), (-4, 1)):
        add_term(p, -12 * c + exponent, -coefficient)

    for exponent, coefficient in ((4, 1), (0, 1), (-4, 1)):
        add_term(p, -16 * c + exponent, coefficient)

    for exponent, coefficient in ((8, 1), (4, 2), (0, 1)):
        add_term(p, exponent, -coefficient)

    return {e: a for e, a in sorted(p.items()) if a}


def main() -> None:
    expected = {
        0: -1,
        4: -1,
        12: 1,
        16: 2,
        20: 2,
        28: -1,
        36: -2,
        40: -2,
        48: 1,
        52: 1,
    }
    actual = landvoy_difference(-3)
    assert actual == expected, (actual, expected)
    assert actual, "The specialized Laurent difference must be nonzero."
    print("c = -3")
    print("P(c,-2c-1,-2c+1) = P(-3,5,7)")
    print("Laurent difference coefficients:", actual)
    print("Nonzero:", bool(actual))


if __name__ == "__main__":
    main()
