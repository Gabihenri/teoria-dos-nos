#!/usr/bin/env python3
"""AH.7.495: certify the domain condition for mixed-radix injectivity."""
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "ah7492", HERE / "verify_stage583cz3ah7_492_lossless_radix_encoding.py"
)
AH492 = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(AH492)


def encode(x, y, base):
    if not (isinstance(x, int) and isinstance(y, int) and isinstance(base, int)):
        raise TypeError("x, y and base must be integers")
    if x < 0 or y < 0 or base <= 0 or x >= base:
        raise ValueError("Require x >= 0, y >= 0, base > 0 and x < base")
    return x + base * y


def decode(n, base):
    if not (isinstance(n, int) and isinstance(base, int)):
        raise TypeError("n and base must be integers")
    if n < 0 or base <= 0:
        raise ValueError("Require n >= 0 and base > 0")
    return n % base, n // base


def verify():
    observed = AH492.verify()
    mx, my, base = (
        observed["max_first_coordinate"],
        observed["max_second_coordinate"],
        observed["radix_base"],
    )
    if (mx, my, base) != (9, 9, 10):
        raise AssertionError("AH.492 observed bounds changed; revisit radix domain")
    if base != mx + 1:
        raise AssertionError("Base must be max_x + 1 for the certified observed domain")
    # Exhaustive finite check on all observed-domain coordinate pairs.
    seen = {}
    for x in range(mx + 1):
        for y in range(my + 1):
            n = encode(x, y, base)
            if n in seen and seen[n] != (x, y):
                raise AssertionError("Collision in observed rectangle")
            seen[n] = (x, y)
            if decode(n, base) != (x, y):
                raise AssertionError("Incorrect Euclidean quotient/remainder decode")
    collision_outside_domain = (base + base * 0) == (0 + base * 1)
    return {
        "observed_max_x": mx,
        "observed_max_y": my,
        "base": base,
        "observed_domain_pair_count": len(seen),
        "observed_domain_injective": True,
        "inverse": "x = n % base; y = n // base",
        "boundary_collision_without_x_lt_base": collision_outside_domain,
        "general_rule": "For nonnegative integer pairs with x <= Mx, choose base = Mx + 1.",
        "scope": "Exact radix-domain condition; application restricted to the AH.492 finite census."
    }


if __name__ == "__main__":
    print(json.dumps(verify(), sort_keys=True))
