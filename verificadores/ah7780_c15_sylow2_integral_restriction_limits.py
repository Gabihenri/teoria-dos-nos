#!/usr/bin/env python3
"""AH.7.780-C15: Sylow-2 subgroups of S4 and limits of restriction."""
from itertools import permutations, combinations
S4=list(permutations(range(4)))
e=(0,1,2,3)
def mul(a,b): return tuple(a[b[i]] for i in range(4))
def inv(a): return tuple(a.index(i) for i in range(4))
def order(a):
 x=e
 for n in range(1,25):
  x=mul(x,a)
  if x==e:return n
def subgroup(gens):
 H={e}; changed=True
 while changed:
  changed=False
  for a in list(H):
   for g in gens:
    for b in (g,inv(g)):
     c=mul(a,b)
     if c not in H:H.add(c);changed=True
 return H
# Every subgroup of order 8 is a Sylow-2 subgroup; enumerate them.
sylow=[]
for gens in combinations(S4,2):
 H=subgroup(gens)
 if len(H)==8 and H not in sylow:sylow.append(H)
assert len(sylow)==3
assert all(all(order(g) in (1,2,4) for g in H) for H in sylow)
# Each is dihedral D8: find a rotation r of order 4 and reflection s
# with srs=r^{-1}, and verify they generate the whole subgroup.
for H in sylow:
 r=next(g for g in H if order(g)==4)
 found=False
 for s in H:
  if order(s)==2 and mul(mul(s,r),s)==inv(r):
   assert subgroup((r,s))==H
   found=True;break
 assert found
# Conjugacy of the three Sylow-2 subgroups.
for H in sylow[1:]:
 assert any({mul(mul(g,h),inv(g)) for h in sylow[0]}==H for g in S4)
assert len(S4)//8==3
# Transfer-restriction has cor o res = 3 id for index-3 inclusions.
# Multiplication by 3 is invertible on 2-primary torsion, but not
# on arbitrary abelian groups (e.g. Z/3Z); no unconditional injectivity.
assert 3%2==1
assert (3*1)%2==1
assert (3*1)%3==0
print("PASS: S4 has exactly three Sylow-2 subgroups, all D8 and conjugate.")
print("PASS: each Sylow-2 subgroup has odd index 3.")
print("CONDITIONAL: restriction is injective on 2-primary cohomology")
print("when transfer-restriction applies to an abelian G-module.")
print("LIMIT: multiplication by 3 is not injective on arbitrary groups;")
print("and C0 is nonabelian in the integral extension, so AH.779 does not transfer.")
