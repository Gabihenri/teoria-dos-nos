#!/usr/bin/env python3
"""AH.7.777-C15: detect the nonzero extension class on C2, not C3."""
from itertools import product
S3=[(i,j) for i in range(3) for j in range(2)]
one=(0,0)
def smul(g,h):
    i,j=g; k,l=h
    return ((i+(-1)**j*k)%3,(j+l)%2)
I=((1,0),(0,1)); R=((0,1),(1,1)); S=((0,1),(1,0))
def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))%2
                       for j in range(2)) for i in range(2))
def mv(A,v):
    return tuple(sum(A[i][j]*v[j] for j in range(2))%2 for i in range(2))
rho={}
for g in S3:
    i,j=g; A=I
    for _ in range(i): A=mm(A,R)
    if j: A=mm(A,S)
    rho[g]=A
V=list(product(range(2),repeat=2)); zero=(0,0)
def va(v,w): return ((v[0]+w[0])%2,(v[1]+w[1])%2)
Ec=[(g,t) for g in S3 for t in range(4) if t%2==g[1]]
def mul(x,y):
    v,g,t=x; w,h,u=y
    return (va(v,mv(rho[g],w)),smul(g,h),(t+u)%4)
def sq(x): return mul(x,x)
identity=(zero,one,0)
E=[(v,g,t) for v in V for g,t in Ec]
assert len(E)==48
# Restriction to C3: the rotation has an order-three lift.
rot=(1,0)
rot_lift=(zero,rot,0)
assert sq(rot_lift)==(zero,(2,0),0)
assert mul(sq(rot_lift),rot_lift)==identity
assert len({identity,rot_lift,sq(rot_lift)})==3
# Restriction to each reflection subgroup C2: every lift squares
# to a nonidentity kernel element, so no section can exist.
reflections=[g for g in S3 if g[1]==1]
assert len(reflections)==3
for g in reflections:
    lifts=[x for x in E if x[1]==g]
    assert len(lifts)==8
    for x in lifts:
        x2=sq(x)
        assert x2!=identity and x2[1]==one
# The obstruction is precisely in the trivial C2 summand:
# projection to C4 pullback coordinate has square 2 for each reflection lift.
for g in reflections:
    for x in [x for x in E if x[1]==g]:
        assert (2*x[2])%4==2
print("PASS: restriction of the nonzero class to C3 is split.")
print("PASS: restriction to every reflection C2 is non-split; all lifts square nontrivially.")
print("Cohomology: H²(S3,F2) -> H²(C2,F2) is detected by reflections; H²(C3,F2)=0.")
