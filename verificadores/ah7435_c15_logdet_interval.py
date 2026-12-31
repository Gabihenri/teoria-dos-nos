#!/usr/bin/env python3
"""Exact algebraic and interval certificate for AH.7.435 (C15 circular units)."""
import sympy as sp
from mpmath import iv

X, Y = sp.symbols("X Y")
q = X**4 - X**3 - 4*X**2 + 4*X + 1
eta2 = X + 2
eta4 = X**3 + 2*X**2
eta7 = 6*X**3 + 5*X**2 - 15*X - 3
u5 = X**3 - 3*X + 1

# Exact identities in Z[X]/(q).
assert sp.rem(eta4*u5**4 - eta2*eta7, q, X) == 0

# Exact norms: resultants are the constant terms of the monic
# characteristic/minimal polynomials, and all are +1.
for unit in (eta2, eta4, eta7, u5):
    assert sp.resultant(q, Y - unit, X).subs(Y, 0) == 1

# SymPy isolates all four real roots using rational intervals.
isolating = sp.polys.polytools.intervals(q, eps=sp.Rational(1, 10**70))
assert len(isolating) == 4
assert all(multiplicity == 1 for _, multiplicity in isolating)

iv.dps = 70

def rational_interval_endpoint(r):
    return iv.mpf(str(int(sp.numer(r)))) / iv.mpf(str(int(sp.denom(r))))

def evaluate_interval(poly, z):
    value = iv.mpf(0)
    for coefficient in sp.Poly(poly, X).all_coeffs():
        value = value*z + int(coefficient)
    return value

# Use the first three ordered real embeddings. All intervals are
# rational isolators; mpmath.iv encloses every logarithm and determinant.
log_matrix = []
for (lower, upper), multiplicity in isolating[:3]:
    z = iv.mpf([rational_interval_endpoint(lower).a,
                rational_interval_endpoint(upper).b])
    log_matrix.append([
        iv.log(abs(evaluate_interval(unit, z)))
        for unit in (eta2, eta4, u5)
    ])

a, b, c = log_matrix
det = (a[0]*(b[1]*c[2] - b[2]*c[1])
       - a[1]*(b[0]*c[2] - b[2]*c[0])
       + a[2]*(b[0]*c[1] - b[1]*c[0]))

# Certified enclosure excludes zero.
assert det.b < 0
assert det.a < det.b

print("Exact relation: eta4*u5^4 = eta2*eta7")
print("Exact norms: all +1")
print("Isolated real roots:", len(isolating))
print("Interval determinant:", det)
print("CERTIFIED: determinant interval is strictly negative.")
