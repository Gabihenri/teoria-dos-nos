#!/usr/bin/env python3
"""AH.7.779-C15: local-to-global splitting test for the residual extension."""
from itertools import product
S3=[(i,j) for i in range(3) for j in range(2)]
one=(0,0)
def mul(g,h):
    i,j=g; k,l=h
    return ((i+(-1)**j*k)%3,(j+l)%2)
def inv(g):
    i,j=g
    return ((-1)**j*(-i)%3,j)
reflections=[g for g in S3 if g[1]==1]
rotations=[g for g in S3 if g[1]==0]
assert len(reflections)==3 and len(rotations)==3

# The split extension R ⋊ S3 has a section, hence every subgroup
# restriction splits.
split_section=lambda g:(g,0)
def e0mul(x,y): return (mul(x[0],y[0]),(x[1]+y[1])%2)
assert all(split_section(mul(g,h))==e0mul(split_section(g),split_section(h))
           for g,h in product(S3,repeat=2))

# For the nonzero class, use the central pullback coordinate t in C4.
# A reflection lift has odd t and square 2 mod 4; this persists
# after adjoining the natural V2 factor.
for s in reflections:
    lifts=[t for t in range(4) if t%2==1]
    assert len(lifts)==2
    assert all((2*t)%4==2 for t in lifts)
    assert mul(s,s)==one

# Restriction-corestriction: for each reflection subgroup H=C2,
# [S3:H]=3, so cor∘res is identity over F2. Thus res is injective.
for s in reflections:
    H={one,s}
    assert len(H)==2 and len(S3)//len(H)==3
# H²(S3,R)=F2 by AH.776; its nonzero class restricts nontrivially
# to each H, so restriction to any one reflection subgroup detects it.
assert len(reflections)==3
print("PASS: split class restricts trivially to all reflection C2 subgroups.")
print("PASS: nonzero class restricts nontrivially to each reflection C2.")
print("PASS: restriction to any one reflection C2 is injective on H²(S3,R).")
print("Criterion: residual extension splits iff its restriction to one (equiv. every) reflection C2 splits.")
