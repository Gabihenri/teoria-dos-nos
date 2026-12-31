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


# Real subfield K+ = Q(zeta_13 + zeta_13^(-1)): exact class-number-one certificate.
x = sp.symbols("x")
minpoly_real = x**6 + x**5 - 5*x**4 - 4*x**3 + 6*x**2 + 3*x - 1
assert sp.Poly(minpoly_real, x, modulus=2).is_irreducible
assert sp.Poly(minpoly_real, x, modulus=7).is_irreducible
fac3 = sp.factor_list(minpoly_real, modulus=3)[1]
fac5 = sp.factor_list(minpoly_real, modulus=5)[1]
assert sorted(sp.degree(g, x) for g, e in fac3) == [3, 3]
assert sorted(sp.degree(g, x) for g, e in fac5) == [2, 2, 2]
discriminant_real = 13**5
minkowski_bound_squared = sp.Rational(720**2, 6**12) * discriminant_real
assert discriminant_real == 371293
assert minkowski_bound_squared < 100
# Thus B_M < 10. For q=2,7 the residue degree is 6; for q=3 it is 3;
# for q=5 it is 2. No prime ideal has norm <= 9, so no nontrivial
# integral ideal has norm <= B_M. Hence h(K+) = 1.
print("OK: K+ degree-6 Minkowski certificate; h(K+)=1")


# Exact circular-unit coordinates in Q(zeta_13)^+.
# epsilon_a = (zeta^(7a)-zeta^(-7a))/(zeta^7-zeta^(-7)), a=2,...,6.
Phi = sp.cyclotomic_poly(13, t)
def red_O(x):
    return sp.rem(sp.expand(x), Phi, t)

eps = []
den = red_O(t**7 - t**6)
den_inv = sp.invert(den, Phi, t)
for a in range(2, 7):
    num = t**((7*a) % 13) - t**((-7*a) % 13)
    eps.append(red_O(num * den_inv))

alpha_exponents = [
    (-1, 0, 1, 0, 0),
    ( 0, 0,-1, 1, 0),
    ( 0, 0, 0, 0,-1),
    ( 0, 1, 0,-1, 0),
    ( 0,-1, 0, 0, 1),
]
for k, exponents in enumerate(alpha_exponents, start=1):
    rhs = sp.Integer(1)
    for unit, exponent in zip(eps, exponents):
        unit_inv = sp.invert(unit, Phi, t)
        rhs = red_O(rhs * (unit**exponent if exponent >= 0 else unit_inv**(-exponent)))
    alpha = red_O(t**k + t**(13-k))
    sign = -1 if k in (2,3,4) else 1
    assert red_O(alpha - sign*rhs) == 0

# alpha_6 = epsilon_2.
assert red_O(t**6 + t**7 - eps[0]) == 0
M13 = sp.Matrix.hstack(*[sp.Matrix(v) for v in alpha_exponents])
assert M13.det() == -1

# F3(zeta_13) = zeta_13^6 * epsilon_2^2 * epsilon_4^(-1).
F3_O = red_O(1 - t**2 + t**4 - t**6 + t**8 - t**10 + t**12)
unit_part = red_O(eps[0]**2 * sp.invert(eps[2], Phi, t))
assert red_O(F3_O - t**6*unit_part) == 0
# Torsion is [F3]^{-1}; coordinates in epsilon basis are (-2,0,1,0,0).
print("OK: exact C13 circular-unit identities, unimodular basis, and torsion coordinates")

v_eps = sp.Matrix([-2, 0, 1, 0, 0])
assert list(M13.inv() * v_eps) == [2, 1, 1, 1, 1]


# Second admissible multiplier a=11=-2 mod 13.
# This is a separate chain map; do not reuse the a=2 domain differential.
F1_alt = t**12 + t**8 + t**7 + t**4 + t**3 + 1
F3_alt = -t**11 + t**9 + t**8 - t**6 + t**4 - t**2 + 1
F3_alt_inv = t**12 - t**11 + t**10 - t**9 + t**8 - t**7 + t**6 + t**3 - t**2 + t - 1
assert (10 * 11**2 - 1) % 13 == 0
assert red_R((t**4 - 1) * F1_alt - (t**11 - 1)) == 0
assert red_R((t - 1) * F3_alt - (t**11 - 1) * F1_alt) == 0
assert F3_alt.subs(t, 1) == 1
assert red_R(F3_alt * F3_alt_inv) == 1
# The two residual units differ by a deck transformation, hence define
# the same Whitehead class after quotienting by the trivial root of unity.
assert red_O(F3_alt - t**9 * F3) == 0
print("OK: second admissible multiplier a=11; same Wh(C_13) class")
