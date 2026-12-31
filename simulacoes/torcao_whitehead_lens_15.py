#!/usr/bin/env python3
"""Exact group-ring and cyclotomic-component checks for L(15,1)."""
import sympy as sp

t = sp.symbols("t")
rel = t**15 - 1
N = sum(t**i for i in range(15))

def red(x, modulus=rel):
    return sp.rem(sp.expand(x), modulus, t)

roots = [a for a in range(15) if (a*a - 1) % 15 == 0]
assert roots == [1, 4, 11, 14]

F1_a1 = 1
F3_a1 = 1
assert red((t - 1)*F1_a1 - (t - 1)) == 0
assert red((t - 1)*F3_a1 - (t - 1)*F1_a1) == 0
assert red(F3_a1) == 1

F1_a4 = 1 + t + t**2 + t**3
F3_a4 = red(F1_a4**2 - N)
F3_a4_inv = (2*t - t**2 - t**3 + t**4 + t**5 - t**6 - t**7
             + 2*t**8 - t**10 - t**11 + 3*t**12 - t**13 - t**14)
assert red((t - 1)*F1_a4 - (t**4 - 1)) == 0
assert red((t - 1)*F3_a4 - (t**4 - 1)*F1_a4) == 0
assert red(F3_a4*F3_a4_inv) == 1
assert red(F3_a4.subs(t, 1) - 1) == 0

# Rational Wedderburn/cyclotomic components for divisors 3, 5, 15.
component_values = {}
component_norms = {}
for conductor in (3, 5, 15):
    phi = sp.cyclotomic_poly(conductor, t)
    value = red(F3_a4, phi)
    component_values[conductor] = value
    component_norms[conductor] = sp.resultant(phi, value, t)
    assert component_norms[conductor] in (1, -1)

assert component_values[3] == 1
assert component_values[5] == t**3
assert component_norms == {3: 1, 5: 1, 15: 1}


# Integral pullback/gluing checks for the factorization
# t^15 - 1 = (t^5 - 1) * Phi_3 * Phi_15.
phi1 = sp.cyclotomic_poly(1, t)
phi3 = sp.cyclotomic_poly(3, t)
phi5 = sp.cyclotomic_poly(5, t)
phi15 = sp.cyclotomic_poly(15, t)
block_b = sp.expand(phi3 * phi15)

assert sp.rem(block_b, t**5 - 1, t) == 3
assert sp.resultant(t**5 - 1, block_b, t) == 3**5
assert sp.resultant(phi1, phi5, t) == 5
assert sp.rem(phi15, phi3, t) == -5*t
assert sp.resultant(phi3, phi15, t) == 5**2


# Finite residue-field factorizations for the Milnor-square K1 terms.
phi5_mod3 = sp.Poly(sp.cyclotomic_poly(5, t), t, modulus=3)
phi3_mod5 = sp.Poly(sp.cyclotomic_poly(3, t), t, modulus=5)
assert phi5_mod3.is_irreducible
assert phi3_mod5.is_irreducible
assert sp.factor_list(t**5 - 1, modulus=3)[1] == [
    (t - 1, 1), (t**4 + t**3 + t**2 + t + 1, 1)
]
assert sp.factor_list(t**2 + t + 1, modulus=5)[1] == [
    (t**2 + t + 1, 1)
]

print("OK: C15 pullback, finite residue-field factorization, and K1-order checks")
print("Phi_3 component:", component_values[3])
print("Phi_5 component:", component_values[5])
print("Phi_15 component:", component_values[15])
print("Norms:", component_norms)
