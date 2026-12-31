#!/usr/bin/env python3
"""Exact group-ring checks for candidate maps L(15,1) -> L(15,1)."""
import sympy as sp

t = sp.symbols("t")
rel = t**15 - 1
N = sum(t**i for i in range(15))

def red(x):
    return sp.rem(sp.expand(x), rel, t)

roots = [a for a in range(15) if (a*a - 1) % 15 == 0]
assert roots == [1, 4, 11, 14]

F1_a1 = 1
F3_a1 = 1
assert red((t - 1)*F1_a1 - (t**1 - 1)) == 0
assert red((t - 1)*F3_a1 - (t**1 - 1)*F1_a1) == 0
assert red(F3_a1*1) == 1
assert F3_a1.subs(t, 1) == 1

F1_a4 = 1 + t + t**2 + t**3
F3_a4 = red(F1_a4**2 - N)
F3_a4_inv = (2*t - t**2 - t**3 + t**4 + t**5 - t**6 - t**7
             + 2*t**8 - t**10 - t**11 + 3*t**12 - t**13 - t**14)
assert red((t - 1)*F1_a4 - (t**4 - 1)) == 0
assert red((t - 1)*F3_a4 - (t**4 - 1)*F1_a4) == 0
assert red(F3_a4*F3_a4_inv) == 1
assert sp.expand(F3_a4.subs(t, 1)) == 1

print("OK: admissible multipliers and exact chain/unit identities for a=1,4")
