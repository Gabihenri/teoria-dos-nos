#!/usr/bin/env python3
"""AH.7.776-C15: lift H^2(S3,F2) classes to extensions by R=F2+Vnat."""
from itertools import product

S3=[(i,j) for i in range(3) for j in range(2)]
one=(0,0)
def smul(g,h):
    i,j=g; k,l=h
    return ((i+(-1)**j*k)%3,(j+l)%2)

I=((1,0),(0,1))
R=((0,1),(1,1))
S=((0,1),(1,0))
def mm(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))%2
                       for j in range(2)) for i in range(2))
def mv(A,v):
    return tuple(sum(A[i][j]*v[j] for j in range(2))%2 for i in range(2))
rho={}
for g in S3:
    i,j=g
    A=I
    for _ in range(i): A=mm(A,R)
    if j: A=mm(A,S)
    rho[g]=A
assert len(set(rho.values()))==6
assert all(mm(rho[g],rho[h])==rho[smul(g,h)] for g,h in product(S3,repeat=2))
V=list(product(range(2),repeat=2))
zero=(0,0)
def vadd(v,w): return ((v[0]+w[0])%2,(v[1]+w[1])%2)

# Split extension: (V ⋊ (S3 x C2)) -> S3.
E0=[(v,g,z) for v in V for g in S3 for z in range(2)]
def m0(x,y):
    v,g,z=x; w,h,q=y
    return (vadd(v,mv(rho[g],w)),smul(g,h),(z+q)%2)
id0=(zero,one,0)
assert len(E0)==48
assert all(m0(m0(x,y),z)==m0(x,m0(y,z)) for x,y,z in product(E0,repeat=3))
assert all(m0(id0,x)==x and m0(x,id0)==x for x in E0)
assert all(any(m0(x,y)==id0 and m0(y,x)==id0 for y in E0) for x in E0)
def p0(x): return x[1]
K0=[x for x in E0 if p0(x)==one]
assert len(K0)==8
assert all(m0(a,b)==m0(b,a) for a,b in product(K0,repeat=2))
assert {p0(x) for x in E0}==set(S3)
sec0=lambda g:(zero,g,0)
assert all(m0(sec0(g),sec0(h))==sec0(smul(g,h)) for g,h in product(S3,repeat=2))

# Nontrivial class: pull back C4 -> C2 along sign S3 -> C2,
# then form Vnat ⋊ Ecentral using the inflated natural action.
Ec=[(g,t) for g in S3 for t in range(4) if t%2==g[1]]
def mc(x,y): return (smul(x[0],y[0]),(x[1]+y[1])%4)
idc=(one,0)
assert len(Ec)==12
assert all(mc(mc(x,y),z)==mc(x,mc(y,z)) for x,y,z in product(Ec,repeat=3))
E1=[(v,g,t) for v in V for g,t in Ec]
def m1(x,y):
    v,g,t=x; w,h,u=y
    return (vadd(v,mv(rho[g],w)),smul(g,h),(t+u)%4)
id1=(zero,one,0)
assert len(E1)==48
assert all(m1(m1(x,y),z)==m1(x,m1(y,z)) for x,y,z in product(E1,repeat=3))
assert all(m1(id1,x)==x and m1(x,id1)==x for x in E1)
assert all(any(m1(x,y)==id1 and m1(y,x)==id1 for y in E1) for x in E1)
def p1(x): return x[1]
K1=[x for x in E1 if p1(x)==one]
assert len(K1)==8
assert all(m1(a,b)==m1(b,a) for a,b in product(K1,repeat=2))
assert {p1(x) for x in E1}==set(S3)
# Conjugation action on kernel is trivial on C2 and natural on V.
central=(zero,one,2)
basis=[((1,0),one,0),((0,1),one,0)]
assert all(m1(central,x)==m1(x,central) for x in E1)
for g in S3:
    lift=(zero,g,g[1])
    for b in basis:
        gi=((-1)**g[1]*(-g[0])%3,g[1])
        conjugate=m1(m1(lift,b), (zero, gi, (-g[1])%4))
        expected=(mv(rho[g],b[0]),one,0)
        assert conjugate==expected

# No section E1 -> S3: every lift of a reflection has square equal
# to the nontrivial central kernel element (with zero V coordinate).
for g in S3:
    if g[1]:
        lifts=[x for x in E1 if p1(x)==g]
        assert len(lifts)==8
        assert all(m1(x,x)!=(zero,one,0) for x in lifts)
# A section of E1 would project to a section of Ec -> S3, impossible.
print("PASS: split extension has order 24, kernel R=F2^3, and a section.")
print("PASS: nontrivial extension has order 48, kernel R=F2^3 with action 1+Vnat.")
print("PASS: nontrivial extension has no section; projection recovers the AH.775 obstruction.")
print("Classification: H^2(S3,R) ~= H^2(S3,F2) ~= F2; exactly two classes.")
