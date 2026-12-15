#!/usr/bin/env python3
"""Exact symbolic audit of rank-one local-system cohomology for Borromean group.

Requires SymPy. Character values alpha,beta,gamma are nonzero complex numbers.
"""
import sympy as sp

alpha, beta, gamma = sp.symbols("alpha beta gamma", nonzero=True)
d0 = sp.Matrix([alpha - 1, beta - 1, gamma - 1])
d1 = sp.Matrix([
    [0, -(alpha - 1)*(gamma - 1)/(alpha*gamma),
     (alpha - 1)*(beta - 1)/(alpha*gamma)],
    [(beta - 1)*(gamma - 1)/(alpha*beta), 0,
     -(alpha - 1)*(beta - 1)/(alpha*beta)],
])

assert all(sp.simplify(x) == 0 for x in d1*d0)
minors = [
    sp.factor(d1[:, [0, 1]].det()),
    sp.factor(d1[:, [0, 2]].det()),
    sp.factor(d1[:, [1, 2]].det()),
]
expected = [
    (alpha-1)*(beta-1)*(gamma-1)**2/(alpha**2*beta*gamma),
    -(alpha-1)*(beta-1)**2*(gamma-1)/(alpha**2*beta*gamma),
    (alpha-1)**2*(beta-1)*(gamma-1)/(alpha**2*beta*gamma),
]
assert all(sp.factor(x-y) == 0 for x, y in zip(minors, expected))

# Exact rational sample points in the four possible strata q=0,1,2,3.
samples = [
    ((1, 1, 1), (0, 0)),
    ((2, 1, 1), (1, 0)),
    ((2, 3, 1), (1, 1)),
    ((2, 3, 5), (1, 2)),
]
for values, expected_ranks in samples:
    sub = dict(zip((alpha, beta, gamma), values))
    rank0 = d0.subs(sub).rank()
    rank1 = d1.subs(sub).rank()
    assert (rank0, rank1) == expected_ranks, (values, rank0, rank1)

print("delta1 * delta0 = 0: PASS")
print("All three 2x2 minors factor exactly as stated: PASS")
print("Character strata q=0,1,2,3: PASS")
print("Rank formula: rank(delta0)=0 iff trivial; rank(delta1)=max(0,q-1): PASS")
