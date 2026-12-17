#!/usr/bin/env python3
"""Exact 2x2 Seifert-matrix checks for Alexander polynomial examples.

Polynomials are represented by integer coefficient lists in ascending powers.
This verifier checks determinants only; it does not certify that a matrix is
realized by a particular knot or that a knot is nontrivial.
"""

from __future__ import annotations


def add(a: list[int], b: list[int]) -> list[int]:
    out = [0] * max(len(a), len(b))
    for i, value in enumerate(a):
        out[i] += value
    for i, value in enumerate(b):
        out[i] += value
    return trim(out)


def scale(a: list[int], c: int) -> list[int]:
    return trim([c * x for x in a])


def mul(a: list[int], b: list[int]) -> list[int]:
    out = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            out[i + j] += x * y
    return trim(out)


def trim(a: list[int]) -> list[int]:
    while len(a) > 1 and a[-1] == 0:
        a.pop()
    return a


def sub(a: list[int], b: list[int]) -> list[int]:
    return add(a, scale(b, -1))


def det_v_minus_t_vt(v: list[list[int]]) -> list[int]:
    """Return det(V - t V^T) for a 2x2 integer matrix."""
    if len(v) != 2 or any(len(row) != 2 for row in v):
        raise ValueError("This verifier accepts exactly 2x2 matrices.")
    a, b = v[0]
    c, d = v[1]
    # Entries: [constant coefficient, coefficient of t].
    m00 = [a, -a]
    m01 = [b, -c]
    m10 = [c, -b]
    m11 = [d, -d]
    return sub(mul(m00, m11), mul(m01, m10))


def remove_laurent_unit(poly: list[int]) -> list[int]:
    """Normalize a monomial unit shift; sign is chosen positive at first term."""
    p = trim(poly[:])
    while len(p) > 1 and p[0] == 0:
        p.pop(0)
    if p and p[0] < 0:
        p = [-x for x in p]
    return trim(p)


def main() -> None:
    trefoil = det_v_minus_t_vt([[1, 0], [-1, 1]])
    pretzel = det_v_minus_t_vt([[1, 3], [2, 6]])
    unknot_empty_determinant = [1]

    assert trefoil == [1, -1, 1], trefoil
    assert remove_laurent_unit(trefoil) == [1, -1, 1]
    assert pretzel == [0, 1], pretzel
    assert remove_laurent_unit(pretzel) == [1]
    assert unknot_empty_determinant == [1]

    print("trefoil det coefficients:", trefoil)
    print("P(-3,5,7) det coefficients:", pretzel)
    print("P(-3,5,7) normalized Alexander class:", remove_laurent_unit(pretzel))
    print("unknot empty determinant:", unknot_empty_determinant)


if __name__ == "__main__":
    main()
