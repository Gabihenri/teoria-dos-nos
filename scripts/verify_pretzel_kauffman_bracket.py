#!/usr/bin/env python3
"""Exact Kauffman bracket of P(-3,5,7) from the Díaz-Manchón formula.

Laurent polynomials are dictionaries exponent -> integer coefficient.
No symbolic algebra dependency is used.
"""
from __future__ import annotations

from collections import defaultdict

Poly = dict[int, int]


def clean(p: dict[int, int]) -> Poly:
    return {e: c for e, c in sorted(p.items()) if c}


def add(*polys: Poly) -> Poly:
    out: dict[int, int] = defaultdict(int)
    for p in polys:
        for e, c in p.items():
            out[e] += c
    return clean(out)


def scale(p: Poly, c: int) -> Poly:
    return clean({e: c * v for e, v in p.items()})


def mul(p: Poly, q: Poly) -> Poly:
    out: dict[int, int] = defaultdict(int)
    for e, c in p.items():
        for f, d in q.items():
            out[e + f] += c * d
    return clean(out)


def monomial_shift(p: Poly, amount: int) -> Poly:
    return clean({e + amount: c for e, c in p.items()})


def power(p: Poly, n: int) -> Poly:
    out = {0: 1}
    for _ in range(n):
        out = mul(out, p)
    return out


def q_integer(a: int) -> Poly:
    """Díaz-Manchón [a], with [0]=0."""
    if a == 0:
        return {}
    sign = 1 if a > 0 else -1
    prefactor = -2 * sign - 3 * a
    out: dict[int, int] = defaultdict(int)
    for i in range(1, abs(a) + 1):
        coefficient = -1 if (a + i) % 2 else 1
        exponent = prefactor + 4 * i * sign
        out[exponent] += coefficient
    return clean(out)


def pretzel_bracket(entries: tuple[int, ...]) -> Poly:
    delta = {-2: -1, 2: -1}
    first = {0: 1}
    second = {0: 1}
    for a in entries:
        factor = add(monomial_shift(delta, a), q_integer(a))
        first = mul(first, factor)
        second = mul(second, q_integer(a))
    delta_squared_minus_one = add(power(delta, 2), {0: -1})
    return add(first, mul(delta_squared_minus_one, second))


def main() -> None:
    result = pretzel_bracket((-3, 5, 7))
    expected = {
        23: 1, 11: -1, 7: -1, -1: -1,
        -5: 1, -13: 1, -17: 1, -25: 1,
    }
    assert result == expected, (result, expected)
    exponents = list(result)
    assert max(exponents) == 23
    assert min(exponents) == -25
    assert max(exponents) - min(exponents) == 48
    print("Kauffman bracket <P(-3,5,7)>:")
    for exponent, coefficient in sorted(result.items(), reverse=True):
        print(f"  A^{exponent}: {coefficient}")
    print("Exponent span:", 48)
    print("Jones span:", 12)


if __name__ == "__main__":
    main()

# CI trigger: workflow definition is now present.
