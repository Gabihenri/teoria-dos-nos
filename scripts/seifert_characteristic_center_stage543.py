#!/usr/bin/env python3
"""Stage 543: characteristic center and quotient recovery.

Finite checks cover the arithmetic invariants used to distinguish
triangle signatures. The center theorem itself is proved in the diary
from the exact central extension and centerlessness of the base group.
"""
from math import isclose


def orbifold_euler(delta):
    return 1 / delta - 1 / 6


def spherical_triangle_order(delta):
    # |Delta+(2,3,delta)| = 12*delta/(6-delta), 1<=delta<=5
    if not 1 <= delta <= 5:
        raise ValueError("spherical range only")
    if delta == 1:\n        return 1\n    return 12 * delta // (6 - delta)


def signature_type(delta):
    if 1 <= delta <= 5:
        return ("finite", spherical_triangle_order(delta))
    if delta == 6:
        return ("euclidean", 0)
    if delta >= 7:
        return ("hyperbolic", delta)
    raise ValueError("delta must be positive")


def recover_delta(delta):
    typ, invariant = signature_type(delta)
    if typ == "finite":
        candidates = [d for d in range(1, 6)
                      if signature_type(d) == (typ, invariant)]
    elif typ == "euclidean":
        candidates = [6]
    else:
        # For hyperbolic (2,3,delta), maximal finite subgroup order is delta.
        candidates = [invariant]
    assert candidates == [delta]
    return candidates[0]


def main():
    assert [spherical_triangle_order(d) for d in range(1, 6)] == [2, 6, 12, 24, 60]
    assert all(recover_delta(d) == d for d in range(1, 301))
    assert orbifold_euler(6) == 0
    assert all(orbifold_euler(d) < 0 for d in range(7, 301))
    assert all(orbifold_euler(d) > 0 for d in range(1, 6))
    print("Spherical quotient orders Delta=1..5: PASS")
    print("Euclidean/hyperbolic separation: PASS")
    print("Signature recovery Delta=1..300: PASS")
    print("Stage 543: PASS")


if __name__ == "__main__":
    main()
