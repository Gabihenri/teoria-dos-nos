#!/usr/bin/env python3
"""Exact Laurent-polynomial and genus-bound certificate for the trefoil."""

from __future__ import annotations
from collections import defaultdict


def add(a: dict[int, int], b: dict[int, int]) -> dict[int, int]:
    out: defaultdict[int, int] = defaultdict(int)
    for k, v in a.items():
        out[k] += v
    for k, v in b.items():
        out[k] += v
    return {k: v for k, v in out.items() if v}


def multiply(a: dict[int, int], b: dict[int, int]) -> dict[int, int]:
    out: defaultdict[int, int] = defaultdict(int)
    for i, x in a.items():
        for j, y in b.items():
            out[i + j] += x * y
    return {k: v for k, v in out.items() if v}


def span(poly: dict[int, int]) -> int:
    if not poly:
        raise ValueError("zero polynomial has no finite span")
    return max(poly) - min(poly)


def main() -> None:
    # V - t V^T = [[1-t, t], [-1, 1-t]]
    one_minus_t = {0: 1, 1: -1}
    determinant = add(multiply(one_minus_t, one_minus_t), {1: 1})
    assert determinant == {0: 1, 1: -1, 2: 1}

    alexander = {-1: 1, 0: -1, 1: 1}
    assert span(alexander) == 2
    lower_bound = (span(alexander) + 1) // 2
    constructed_genus = 1
    assert lower_bound == constructed_genus == 1

    print(f"determinant_coefficients={dict(sorted(determinant.items()))}")
    print(f"alexander_laurent_coefficients={dict(sorted(alexander.items()))}")
    print(f"alexander_span={span(alexander)}")
    print(f"genus_lower_bound={lower_bound}")
    print(f"constructed_surface_genus={constructed_genus}")
    print("minimal_genus=1")
    print("scope=exact algebra and bound arithmetic; general theorem is cited")


if __name__ == "__main__":
    main()
