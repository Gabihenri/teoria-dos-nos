#!/usr/bin/env python3
"""Exact chain-map checks for L(13,1) -> L(13,10), multiplier a=2."""
import sympy as sp

t = sp.symbols("t")
p = 13
rel = t**p - 1
N = sum(t**i for i in range(p))

def red(x):
    return sp.rem(sp.expand(x), rel, t)

# q'=10, r'=4, and q' * a^2 = 40 = 1 mod 13.
F1 = -t - t**2 - t**5 - t**6 - t**9 - t**10
F2 = F1
F3 = red((t + 1) * F2 + N)
F3_inv = t**12 - t**11 + t**10 - t**9 + t**8 - t**7 + t**6 - t**5 + t**4 - t**3 + t**2

assert (10 * 2**2 - 1) % 13 == 0
assert (10 * 4 - 1) % 13 == 0
assert red((t**4 - 1) * F1 - (t**2 - 1)) == 0
assert red((t - 1) * F3 - (t**2 - 1) * F2) == 0
assert red(N * F2 - F1 * N) == 0
assert F3.subs(t, 1) == 1
assert red(F3 * F3_inv) == 1

# F3 is the residual unit in the mapping-cone reduction; torsion convention
# inherited from the earlier lens-space calculations gives [F3]^{-1}.
print("OK: C13 chain identities, degree +1, and integral inverse")
print("F1 =", F1)
print("F3 =", F3)
print("F3_inverse =", F3_inv)
