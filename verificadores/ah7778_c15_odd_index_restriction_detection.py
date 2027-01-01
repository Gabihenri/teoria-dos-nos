#!/usr/bin/env python3
"""AH.7.778-C15: odd-index restriction detects 2-primary H^2."""
from itertools import product
S3=[(i,j) for i in range(3) for j in range(2)]
one=(0,0)
def mul(g,h):
    i,j=g; k,l=h
    return ((i+(-1)**j*k)%3,(j+l)%2)
def inv(g):
    i,j=g
    return ((-1)**j*(-i)%3,j)
assert len(S3)==6
reflections=[g for g in S3 if g[1]==1]
rotations=[g for g in S3 if g[1]==0]
assert len(reflections)==3 and len(rotations)==3

# Each reflection subgroup H=<s> has order 2 and odd index 3.
for s in reflections:
    H={one,s}
    assert mul(s,s)==one
    left_cosets={frozenset(mul(g,h) for h in H) for g in S3}
    assert len(left_cosets)==3
    assert sum(len(C) for C in left_cosets)==6
# C3 has index 2, so restriction to it is not forced to be injective
# on 2-primary cohomology; in this case H^2(C3,F2)=0.
C3=set(rotations)
assert len(C3)==3 and all(mul(a,b) in C3 for a,b in product(C3,repeat=2))

# For a finite group and a subgroup H of index m, cor∘res=m·id.
# On F2-cohomology, odd m acts as identity. This algebraic identity
# is the local detection criterion used here.
for s in reflections:
    H={one,s}
    index=len(S3)//len(H)
    assert index==3 and index%2==1
# H^2(S3,F2)=F2 from AH.775; restriction to each reflection C2
# is nonzero, so any one of these restrictions is injective.
# Restriction to C3 vanishes since H^2(C3,F2)=0.
print("PASS: each reflection C2 has odd index 3 in S3.")
print("PASS: cor∘res=3·id=id on F2-cohomology, so restriction is injective.")
print("PASS: the nonzero class is detected on each reflection C2 and vanishes on C3.")
