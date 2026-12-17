#!/usr/bin/env python3
"""AH.7.497: fixed-width information lower bound for finite injective codes."""
import itertools
import json
import math


def mixed_code(coords, bounds):
    if len(coords) != len(bounds) or not bounds:
        raise ValueError("dimension mismatch or empty bounds")
    value = 0
    multiplier = 1
    for x, m in zip(coords, bounds):
        if not isinstance(m, int) or m < 0 or not isinstance(x, int) or not 0 <= x <= m:
            raise ValueError("coordinate outside finite box")
        value += multiplier * x
        multiplier *= m + 1
    return value


def minimum_bits(cardinality):
    if not isinstance(cardinality, int) or cardinality < 1:
        raise ValueError("cardinality must be positive")
    return (cardinality - 1).bit_length()


def verify():
    cases = [(0,), (1,), (2,), (3,), (1, 1), (2, 3), (1, 2, 1), (2, 0, 3)]
    checked = 0
    rows = []
    for bounds in cases:
        vectors = itertools.product(*(range(m + 1) for m in bounds))
        codes = [mixed_code(v, bounds) for v in vectors]
        n = math.prod(m + 1 for m in bounds)
        if len(codes) != n or len(set(codes)) != n:
            raise AssertionError("encoding is not injective")
        if set(codes) != set(range(n)):
            raise AssertionError("image is not contiguous")
        bits = minimum_bits(n)
        if 2 ** bits < n or (bits > 0 and 2 ** (bits - 1) >= n):
            raise AssertionError("bit lower bound calculation failed")
        rows.append({"bounds": bounds, "cardinality": n, "max_code": max(codes), "minimum_fixed_bits": bits})
        checked += n
    return {
        "boxes_checked": len(cases),
        "vectors_checked": checked,
        "all_images_contiguous": True,
        "fixed_width_lower_bound_attained": True,
        "cases": rows,
        "scope": "Injective fixed-width binary codes for explicitly bounded finite domains."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
