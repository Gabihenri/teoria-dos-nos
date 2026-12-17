#!/usr/bin/env python3
"""AH.7.496: exact mixed-radix encoding for bounded integer vectors."""
import itertools
import json


def _validate_bounds(bounds):
    if not bounds or any(not isinstance(m, int) or m < 0 for m in bounds):
        raise ValueError("bounds must be a nonempty sequence of nonnegative integers")
    return tuple(m + 1 for m in bounds)


def encode_mixed(coords, bounds):
    radices = _validate_bounds(bounds)
    coords = tuple(coords)
    if len(coords) != len(radices):
        raise ValueError("coordinate and bound dimensions differ")
    value = 0
    multiplier = 1
    for x, radix in zip(coords, radices):
        if not isinstance(x, int) or x < 0 or x >= radix:
            raise ValueError("coordinate outside declared bound")
        value += x * multiplier
        multiplier *= radix
    return value


def decode_mixed(value, bounds):
    radices = _validate_bounds(bounds)
    if not isinstance(value, int) or value < 0:
        raise ValueError("encoded value must be a nonnegative integer")
    total = 1
    for radix in radices:
        total *= radix
    if value >= total:
        raise ValueError("encoded value outside declared code range")
    coords = []
    remainder = value
    for radix in radices:
        coords.append(remainder % radix)
        remainder //= radix
    return tuple(coords)


def verify():
    cases = [(0,), (3,), (1, 2), (2, 0, 4), (1, 3, 2, 1)]
    checked = 0
    for bounds in cases:
        seen = {}
        ranges = [range(m + 1) for m in bounds]
        for coords in itertools.product(*ranges):
            code = encode_mixed(coords, bounds)
            if code in seen and seen[code] != coords:
                raise AssertionError("mixed-radix collision")
            if decode_mixed(code, bounds) != coords:
                raise AssertionError("mixed-radix round-trip failure")
            seen[code] = coords
            checked += 1
        expected_size = 1
        for m in bounds:
            expected_size *= m + 1
        if len(seen) != expected_size or set(seen) != set(range(expected_size)):
            raise AssertionError("code image is not the full expected interval")
    # Explicitly recover AH.495 as the 2D, 9-by-9 case.
    ah495_bounds = (9, 9)
    ah495_codes = {
        encode_mixed((x, y), ah495_bounds)
        for x in range(10) for y in range(10)
    }
    if len(ah495_codes) != 100 or max(ah495_codes) != 99:
        raise AssertionError("AH.495 specialization failed")
    return {
        "cases": len(cases),
        "vectors_checked": checked,
        "all_round_trips_exact": True,
        "all_code_images_are_contiguous": True,
        "ah495_specialization_codes": len(ah495_codes),
        "scope": "Finite bounded nonnegative integer vectors; coordinate order and bounds are part of the scheme."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
