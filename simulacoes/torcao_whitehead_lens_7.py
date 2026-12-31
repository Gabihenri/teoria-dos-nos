#!/usr/bin/env python3
"""Exact checks for the L(7,1)->L(7,2) Davis-Kirk mapping-cone torsion.

Uses SymPy over Z[t]/(t^7-1) and Z[t]/Phi_7(t).
"""
import sympy as sp

t = sp.symbols("t")
Rrel = t**7 - 1
Phi = sum(t**i for i in range(7))
N = Phi
F1 = 1 + t + t**4 + t**5
F3 = t - t**3 + t**5
u = t**2 - 1
v = t**4 - 1

def red_R(x):
    return sp.rem(sp.expand(x), Rrel, t)

def red_O(x):
    return sp.rem(sp.expand(x), Phi, t)

# Chain-map equations in the common group-ring identification.
assert red_R(v * F1 - u) == 0
assert red_R((t - 1) * F3 - u * F1) == 0
assert red_R(N * F1 - F1 * N) == 0
assert sp.expand(F3.subs(t, 1)) == 1

# Unit inverse in the integral group ring.
F3_inv = t**2 - t**3 + t**4 - t**5 + t**6
assert red_R(F3 * F3_inv) == 1

# Splitting and basis changes used in the two elementary cancellations.
assert red_R((1 + t**2) * F1 - N) == 1
# In the basis v=(0,1), s=(-1,1+t^2), the reduced d3 row is
# ((t-1)(1+t^2), 1), and d4 lies in its kernel with parameter F3.
assert red_R((t - 1) * (1 + t**2) * F3 - (t**2 - 1)) == 0

# Cyclotomic-unit coordinate identity:
# F3(zeta_7) = zeta_7^3 * alpha^(-2) * beta^(-1).
alpha = t + t**6
beta = t**2 + t**5
alpha_inv = -t**4 - t**3 - 1
beta_inv = t**5 + t**4 + t**3 + t**2
rhs = red_O(t**3 * alpha_inv**2 * beta_inv)
assert red_O(F3 - rhs) == 0

print("OK: chain-map equations, unit inverse, cancellation, and Wh(C7) coordinates")
print("F3 inverse in Z[C7]:", F3_inv)
print("F3(zeta7) = zeta7^3 * alpha^(-2) * beta^(-1)")
