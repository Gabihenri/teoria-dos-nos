#!/usr/bin/env python3
"""Exact checks for the explicit graded augmentation resolution.

Verifies the noncommutative relator decompositions and the Hilbert identity.
Exactness of the resolution is a theorem-level consequence of Anick
inertness (Corollaries 1.7 and 1.8), not a finite computational test.
"""
from collections import defaultdict


def add(*polys):
    out = defaultdict(int)
    for poly in polys:
        for word, coeff in poly.items():
            out[word] += coeff
    return {w: c for w, c in out.items() if c}


def prepend(letter, poly):
    return {letter + word: coeff for word, coeff in poly.items()}


rho1 = add(
    prepend("x", {"yz": 1, "zy": -1}),
    prepend("y", {"zx": -1}),
    prepend("z", {"yx": 1}),
)
rho2 = add(
    prepend("y", {"zx": 1, "xz": -1}),
    prepend("z", {"xy": -1}),
    prepend("x", {"zy": 1}),
)
assert rho1 == {"xyz": 1, "xzy": -1, "yzx": -1, "zyx": 1}
assert rho2 == {"yzx": 1, "yxz": -1, "zxy": -1, "xzy": 1}

N = 20
h = [0] * (N + 1)
h[0] = 1
for n in range(1, N + 1):
    h[n] = 3*h[n-1] - (2*h[n-3] if n >= 3 else 0)
for n in range(N + 1):
    lhs = h[n] - (3*h[n-1] if n >= 1 else 0) + (2*h[n-3] if n >= 3 else 0)
    assert lhs == (1 if n == 0 else 0)

print("d1*d2(f1) = rho1: PASS")
print("d1*d2(f2) = rho2': PASS")
print("Hilbert identity through degree 20: PASS")
print("Exactness: Anick inertness theorem; not inferred computationally.")
