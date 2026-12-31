#!/usr/bin/env python3
"""Exact checks for the Davis-Kirk map L(11,1) -> L(11,3), a=2."""
import sympy as sp

t = sp.symbols("t")
p = 11
Rrel = t**p - 1
N = sum(t**i for i in range(p))

def red_R(x):
    return sp.rem(sp.expand(x), Rrel, t)

# Davis-Kirk (11.8): q'=3, a=2, r=1, r'=4.
F1 = red_R(sum(t**(4*j) for j in range(6)))
F2 = F1  # xi = 0 in (11.9)
F3 = red_R((1 + t) * F2 - N)  # augmentation 1
F3_inv = t**10 - t**9 + t**8 - t**7 + t**6 - t**5 + t**4 - t**3 + t**2

assert red_R((t**4 - 1) * F1 - (t**2 - 1)) == 0
assert red_R((t - 1) * F3 - (t**2 - 1) * F2) == 0
assert red_R(N * F2 - F1 * N) == 0
assert sp.expand(F3.subs(t, 1)) == 1
assert red_R(F3 * F3_inv) == 1

# Homotopy criterion and non-homeomorphism orbit for q=1, q'=3.
assert (3 * 2**2 - 1) % 11 == 0
assert 3 not in {1, 10}  # {+1,-1} is the homeomorphism orbit of q=1.

print("OK: exact chain map, degree +1, and integral inverse in Z[C_11]")
print("F1 =", F1)
print("F3 =", F3)
print("F3 inverse =", F3_inv)
