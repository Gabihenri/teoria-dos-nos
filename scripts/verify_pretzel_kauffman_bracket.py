#!/usr/bin/env python3
"""Exact bracket and normalized Jones polynomial for P(-3,5,7).

Uses the Díaz-Manchón closed pretzel-bracket formula and Landvoy's
orientation/writhe formula. Laurent polynomials are integer dictionaries.
No external symbolic algebra dependency is required.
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


def scale(p: Poly, coefficient: int) -> Poly:
    return clean({e: coefficient * c for e, c in p.items()})


def mul(p: Poly, q: Poly) -> Poly:
    out: dict[int, int] = defaultdict(int)
    for e, c in p.items():
        for f, d in q.items():
            out[e + f] += c * d
    return clean(out)


def monomial_shift(p: Poly, amount: int) -> Poly:
    return clean({e + amount: c for e, c in p.items()})


def power(p: Poly, n: int) -> Poly:
    result = {0: 1}
    for _ in range(n):
        result = mul(result, p)
    return result


def q_integer(a: int) -> Poly:
    """Díaz-Manchón [a], with [0]=0."""
    if a == 0:
        return {}
    sign = 1 if a > 0 else -1
    prefactor = -2 * sign - 3 * a
    out: dict[int, int] = defaultdict(int)
    for i in range(1, abs(a) + 1):
        coefficient = 1 if (a + i) % 2 == 0 else -1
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
    return add(first, mul(add(power(delta, 2), {0: -1}), second))


def divide_by_one_plus_a4(poly: Poly) -> Poly:
    """Exact Laurent division by 1+A^4; raise if the remainder is nonzero."""
    remainder = dict(poly)
    quotient: dict[int, int] = {}
    while remainder:
        exponent = min(remainder)
        coefficient = remainder.pop(exponent)
        quotient[exponent] = quotient.get(exponent, 0) + coefficient
        next_exponent = exponent + 4
        remainder[next_exponent] = remainder.get(next_exponent, 0) - coefficient
        if remainder[next_exponent] == 0:
            del remainder[next_exponent]
    return clean(quotient)


def divide_bracket_by_delta(bracket: Poly) -> Poly:
    # delta = -A^-2(1+A^4), so bracket/delta = (-A^2 bracket)/(1+A^4).
    return divide_by_one_plus_a4(scale(monomial_shift(bracket, 2), -1))


def writhe_pretzel(entries: tuple[int, int, int],
                   orientation: tuple[int, int, int]) -> int:
    """Landvoy Lemma 3.1 for a three-box oriented pretzel."""
    c1, c2, c3 = entries
    a1, a2, a3 = orientation
    if any(a not in (-1, 1) for a in orientation):
        raise ValueError("orientation entries must be +/-1")
    return a1 * a2 * c1 - a2 * a3 * c2 + a1 * a3 * c3


def normalized_jones_t(bracket: Poly, writhe: int) -> Poly:
    """Return V_1(t), normalized by V_1(unknot)=1, with A=t^(-1/4)."""
    bracket_over_delta = divide_bracket_by_delta(bracket)
    exponent_shift = -3 * writhe
    sign = -1 if exponent_shift % 2 else 1
    jones_a = scale(monomial_shift(bracket_over_delta, exponent_shift), sign)
    result: dict[int, int] = {}
    for exponent, coefficient in jones_a.items():
        if exponent % 4:
            raise AssertionError(
                f"A exponent {exponent} is not divisible by 4 after normalization"
            )
        t_exponent = -(exponent // 4)
        result[t_exponent] = coefficient
    return clean(result)


def main() -> None:
    entries = (-3, 5, 7)
    orientation = (1, -1, -1)
    bracket = pretzel_bracket(entries)
    expected_bracket = {
        23: 1, 11: -1, 7: -1, -1: -1,
        -5: 1, -13: 1, -17: 1, -25: 1,
    }
    assert bracket == expected_bracket, (bracket, expected_bracket)

    writhe = writhe_pretzel(entries, orientation)
    assert writhe == -9, writhe

    jones = normalized_jones_t(bracket, writhe)
    expected_jones = {
        -1: 1, -2: -1, -3: 2, -4: -1, -5: 1,
        -7: -1, -8: 1, -9: -2, -10: 1, -11: -1, -12: 1,
    }
    assert jones == expected_jones, (jones, expected_jones)

    print("orientation:", orientation)
    print("writhe:", writhe)
    print("normalized Jones polynomial V_1(t), V_1(unknot)=1:")
    for exponent, coefficient in sorted(jones.items(), reverse=True):
        print(f"  t^{exponent}: {coefficient}")
    print("Jones span:", max(jones) - min(jones))


if __name__ == "__main__":
    main()
