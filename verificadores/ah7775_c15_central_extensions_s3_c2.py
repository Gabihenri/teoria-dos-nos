#!/usr/bin/env python3
"""AH.7.775-C15: classify central C2-extensions of S3."""
from itertools import product

S3=[(i,j) for i in range(3) for j in range(2)]
def mul(g,h):
    i,j=g; k,l=h
    return ((i+(-1)**j*k)%3,(j+l)%2)
one=(0,0)
def inv(g):
    return ((-1)**g[1]*(-g[0])%3,g[1])

# Trivial central extension C2 x S3.
E0=[(g,z) for g in S3 for z in range(2)]
def m0(x,y): return (mul(x[0],y[0]),(x[1]+y[1])%2)
assert len(E0)==12
assert all(m0(m0(x,y),z)==m0(x,m0(y,z)) for x,y,z in product(E0,repeat=3))
assert all(m0((one,0),x)==x for x in E0)
assert all(any(m0(x,y)==(one,0) and m0(y,x)==(one,0) for y in E0) for x in E0)

# Nontrivial extension: pullback of C4 -> C2 along sign S3 -> C2.
E1=[(g,t) for g in S3 for t in range(4) if t%2==g[1]]
def m1(x,y): return (mul(x[0],y[0]),(x[1]+y[1])%4)
identity=(one,0)
assert len(E1)==12
assert all(m1(m1(x,y),z)==m1(x,m1(y,z)) for x,y,z in product(E1,repeat=3))
assert all(m1(identity,x)==x and m1(x,identity)==x for x in E1)
assert all(any(m1(x,y)==identity and m1(y,x)==identity for y in E1) for x in E1)

# Projection is a surjective homomorphism with central kernel C2.
def proj(x): return x[0]
assert {proj(x) for x in E1}==set(S3)
ker=[x for x in E1 if proj(x)==one]
assert len(ker)==2 and ker==[(one,0),(one,2)]
assert all(m1(k,x)==m1(x,k) for k in ker for x in E1)

# No section exists: every lift of a reflection has order four,
# whereas a reflection in S3 has order two.
reflections=[g for g in S3 if g[1]==1]
for g in reflections:
    lifts=[x for x in E1 if proj(x)==g]
    assert len(lifts)==2
    assert all(m1(x,x)!=(identity) for x in lifts)
# Split extension has an obvious section.
section=lambda g:(g,0)
assert all(m0(section(mul(g,h)),(one,0))==m0(section(g),section(h))
           for g,h in product(S3,repeat=2))

# The nontrivial extension is C3 semidirect C4: choose r=(rotation,0)
# and t=(reflection,1), check orders and inversion relation.
r=((1,0),0)
t=((0,1),1)
def powe(x,n):
    y=identity
    for _ in range(n): y=m1(y,x)
    return y
assert powe(r,3)==identity and powe(t,4)==identity and powe(t,2)!=(identity)
assert m1(m1(t,r),powe(t,3))==((2,0),0)  # t r t^-1 = r^-1

print("PASS: two central extension classes represented by C2 x S3 and C3 ⋊ C4.")
print("PASS: the pullback extension has central kernel C2 and no section.")
print("H^2(S3,F2) ≅ F2: one split and one non-split class (LHS reduction to C2).")
