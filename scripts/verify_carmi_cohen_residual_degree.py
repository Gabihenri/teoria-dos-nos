#!/usr/bin/env python3
"""Exact algebraic reproduction of the residual-twist degree obstruction.

This verifies the Laurent recurrence reported in an external audit. It does
not verify the geometric identification of the diagram in Carmi--Cohen v1.
"""
from __future__ import annotations


def add(a: dict[int, int], b: dict[int, int]) -> dict[int, int]:
    out = dict(a)
    for k, v in b.items():
        out[k] = out.get(k, 0) + v
        if out[k] == 0:
            del out[k]
    return out


def shift(a: dict[int, int], n: int) -> dict[int, int]:
    return {k + n: v for k, v in a.items()}


def mul(a: dict[int, int], b: dict[int, int]) -> dict[int, int]:
    out: dict[int, int] = {}
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] = out.get(i + j, 0) + x * y
    return {k: v for k, v in out.items() if v}


Pair = tuple[dict[int, int], dict[int, int]]  # A(p) + x B(p)


def pair_mul(a: Pair, b: Pair) -> Pair:
    A, B = a
    C, D = b
    scalar = add(mul(A, C), mul(B, D))
    xpart = add(add(mul(A, D), mul(B, C)), shift(mul(B, D), 1))
    return scalar, xpart


def x_power(n: int) -> Pair:
    result: Pair = ({0: 1}, {})
    x: Pair = ({}, {0: 1})
    for _ in range(n):
        result = pair_mul(result, x)
    return result


def to_p_basis(poly_x: dict[int, int]) -> Pair:
    A: dict[int, int] = {}
    B: dict[int, int] = {}
    for exponent, coefficient in poly_x.items():
        a, b = x_power(exponent)
        A = add(A, {k: coefficient * v for k, v in a.items()})
        B = add(B, {k: coefficient * v for k, v in b.items()})
    return A, B


def anchor_twist_correction(smoothing: dict[int, int]) -> dict[int, int]:
    """Return x^2*p*H for p=x-x^-1 and a Laurent smoothing H."""
    x2 = {2: 1}
    p = {1: 1, -1: -1}
    return mul(mul(x2, p), smoothing)


def smoothing_correction() -> dict[int, int]:
    """Correction for H=-x-x^5."""
    return anchor_twist_correction({1: -1, 5: -1})


def unlink_smoothing_correction() -> dict[int, int]:
    """Correction for the two-component unlink smoothing H=-(x+x^-1)."""
    return anchor_twist_correction({1: -1, -1: -1})


def anchor_twist_residual(m: int, correction: dict[int, int]) -> dict[int, int]:
    """Jones polynomial after m full twists on an anchor with V_0=1."""
    if m < 0:
        raise ValueError("m must be nonnegative")
    result = {0: 1}
    for _ in range(m):
        result = add(shift(result, 4), correction)
    return result


def residual_polynomial(L: int) -> dict[int, int]:
    if L < 1 or L % 2 == 0:
        raise ValueError("L must be a positive odd integer")
    m = (L - 1) // 2
    base = {2: 1, 6: 1, 8: -1}
    correction = {2: 1, 4: -1, 6: 1, 8: -1}
    result = shift(base, 4 * m)
    for j in range(m):
        result = add(result, shift(correction, 4 * j))
    return result


def summary(L: int) -> dict[str, int]:
    A, B = to_p_basis(residual_polynomial(L))
    degree = max(max(A, default=-1), max(B, default=-1))
    return {
        "L": L,
        "degree_p": degree,
        "b_leading": B.get(degree, 0),
        "degree_A": max(A, default=-1),
        "degree_B": max(B, default=-1),
    }



def unknot_anchor_residual(m: int) -> dict[int, int]:
    """R_m for the crossing-flipped trefoil unknot anchor with m positive full twists."""
    return anchor_twist_residual(m, smoothing_correction())


def unknot_anchor_summary(m: int) -> dict[str, int]:
    A, B = to_p_basis(unknot_anchor_residual(m))
    degree = max(max(A, default=-1), max(B, default=-1))
    return {
        "m": m,
        "degree_p": degree,
        "b_leading": B.get(degree, 0),
        "degree_A": max(A, default=-1),
        "degree_B": max(B, default=-1),
    }


def main() -> None:
    assert smoothing_correction() == {2: 1, 4: -1, 6: 1, 8: -1}
    expected = {1: 7, 3: 11, 5: 15, 23: 51}
    for L, degree in expected.items():
        result = summary(L)
        assert result["degree_p"] == degree, result
        assert result["b_leading"] == -1, result
        print(result)
    for m in range(1, 51):
        result = unknot_anchor_summary(m)
        assert result["degree_p"] == 4 * m + 3, result
        assert result["b_leading"] == -1, result


if __name__ == "__main__":
    main()

# Reproducibility note: this checks algebra only, not the source diagram identification.
