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

# Exact circular-unit basis comparison in Q(zeta_11)^+.
# epsilon_a = (zeta^(6a)-zeta^(-6a))/(zeta^6-zeta^(-6)), since 2^{-1}=6 mod 11.
eps = []
den = t**6 - t**5
den_inv = sp.invert(red_O(den), Phi, t)
for a in range(2, 6):
    num = t**((6*a) % 11) - t**((-6*a) % 11)
    eps.append(red_O(num * den_inv))
alphas4 = [t**k + t**(11-k) for k in range(1, 5)]
eps_exponents = [(-1,0,1,0), (0,1,-1,0), (0,0,0,-1), (0,-1,0,1)]
for alpha, exponents in zip(alphas4, eps_exponents):
    rhs_unit = sp.Integer(1)
    for unit, exponent in zip(eps, exponents):
        unit_inv = sp.invert(red_O(unit), Phi, t)
        rhs_unit = red_O(rhs_unit * (red_O(unit)**exponent if exponent >= 0 else unit_inv**(-exponent)))
    assert red_O(alpha - rhs_unit) == 0 if exponents == (-1,0,1,0) else red_O(alpha + rhs_unit) == 0

M = sp.Matrix([
    [-1, 0, 0, 0],
    [ 0, 1, 0,-1],
    [ 1,-1, 0, 0],
    [ 0, 0,-1, 1],
])
assert M.det() == 1
# Torion alpha coordinates (2,1,1,1) transformed by M.
eps_coordinates = list(M * sp.Matrix([2,1,1,1]))
assert eps_coordinates == [-2, 0, 1, 0]
print("OK: exact circular-unit identities and unimodular basis change in C11")


# Second admissible multiplier a=9=-2 mod 11.
# This is a separate chain map; do not reuse the a=2 domain differential.
F1_alt = t**8 + t**5 + t**4 + t + 1
F3_alt = -t**10 + t**8 + t**5 - t**3 + t
F3_alt_inv = t**10 - t**9 + t**8 - t**7 + t**6 + t**3 - t**2 + t - 1
assert (3 * 9**2 - 1) % 11 == 0
assert red_R((t**4 - 1) * F1_alt - (t**9 - 1)) == 0
assert red_R((t - 1) * F3_alt - (t**9 - 1) * F1_alt) == 0
assert F3_alt.subs(t, 1) == 1
assert red_R(F3_alt * F3_alt_inv) == 1
# The two residual units differ by a deck transformation, hence define
# the same Whitehead class after quotienting by the trivial root of unity.
assert red_O(F3_alt - t**7 * F3) == 0
print("OK: second admissible multiplier a=9; same Wh(C_11) class")
