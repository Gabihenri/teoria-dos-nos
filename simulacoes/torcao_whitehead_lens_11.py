#!/usr/bin/env python3
"""Exact checks for the Davis-Kirk map L(11,1) -> L(11,3), a=2."""
import sympy as sp
from itertools import product

t = sp.symbols("t")
p = 11
Rrel = t**p - 1
Phi = sp.cyclotomic_poly(p, t)
N = sum(t**i for i in range(p))

def red_R(x):
    return sp.rem(sp.expand(x), Rrel, t)

def red_O(x):
    return sp.rem(sp.expand(x), Phi, t)

F1 = red_R(sum(t**(4*j) for j in range(6)))
F2 = F1
F3 = red_R((1 + t) * F2 - N)
F3_inv = t**10 - t**9 + t**8 - t**7 + t**6 - t**5 + t**4 - t**3 + t**2

assert red_R((t**4 - 1) * F1 - (t**2 - 1)) == 0
assert red_R((t - 1) * F3 - (t**2 - 1) * F2) == 0
assert red_R(N * F2 - F1 * N) == 0
assert F3.subs(t, 1) == 1
assert red_R(F3 * F3_inv) == 1
assert (3 * 2**2 - 1) % 11 == 0

alphas = [t**k + t**(11-k) for k in range(1, 6)]
rhs = t**5
for alpha, exponent in zip(alphas, (-3, -2, -2, -2, -1)):
    alpha_inv = sp.invert(red_O(alpha), Phi, t)
    rhs = red_O(rhs * (red_O(alpha)**exponent if exponent >= 0 else alpha_inv**(-exponent)))
assert red_O(F3 - rhs) == 0

prod_alpha = sp.Integer(1)
for alpha in alphas:
    prod_alpha = red_O(prod_alpha * alpha)
assert red_O(prod_alpha + 1) == 0

# Residual condition and integral coordinates in the explicit congruence lattice.
assert pow(2, 5, 11) == 10  # -1 mod 11
# (2,1,1,1) = 2*(1,-1,0,0)+3*(0,1,-1,0)+4*(0,0,1,-1)+(0,0,0,5)
gamma_coordinates = (2, 3, 4, 1)
reconstructed = (
    gamma_coordinates[0],
    -gamma_coordinates[0] + gamma_coordinates[1],
    -gamma_coordinates[1] + gamma_coordinates[2],
    -gamma_coordinates[2] + 5 * gamma_coordinates[3],
)
assert reconstructed == (2, 1, 1, 1)

print("OK: exact C11 chain map, cyclotomic identity, residual condition, and lattice coordinates")

# Real subfield K+ = Q(zeta_11 + zeta_11^(-1)): Minkowski class-number check.
x = sp.symbols("x")
minpoly_real = x**5 + x**4 - 4*x**3 - 3*x**2 + 3*x + 1
assert sp.Poly(minpoly_real, x, modulus=2).is_irreducible
assert sp.Poly(minpoly_real, x, modulus=3).is_irreducible
discriminant_real = 11**4
minkowski_bound = sp.Rational(sp.factorial(5), 5**5) * 121
assert discriminant_real == 14641
assert minkowski_bound == sp.Rational(2904, 625)
assert minkowski_bound < 5
# Inertness of 2 and 3 excludes prime ideals of norms 2, 3, and 4.
print("OK: K+ degree-5 Minkowski bound and inertness checks; h(K+)=1")
