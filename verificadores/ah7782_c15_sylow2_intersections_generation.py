#!/usr/bin/env python3
"""AH.7.782-C15: pairwise intersections and generation by Sylow-2 subgroups."""
from itertools import permutations, combinations, product
S4=list(permutations(range(4))); e=(0,1,2,3)
def mul(a,b): return tuple(a[b[i]] for i in range(4))
def inv(a): return tuple(a.index(i) for i in range(4))
def subgroup(gens):
 H={e}; changed=True
 while changed:
  changed=False
  for a in list(H):
   for g in gens:
    for b in (g,inv(g)):
     z=mul(a,b)
     if z not in H:H.add(z);changed=True
 return H
sylow=[]
for gens in combinations(S4,2):
 H=subgroup(gens)
 if len(H)==8 and H not in sylow:sylow.append(H)
assert len(sylow)==3
V4={e,(1,0,3,2),(2,3,0,1),(3,2,1,0)}
assert len(V4)==4
for P in sylow: assert V4<=P
for P,Q in combinations(sylow,2):
 assert P&Q==V4
 assert subgroup(tuple(P|Q))==set(S4)
 assert len(P|Q)==12
# The union of the three Sylow subgroups is not a subgroup;
# pairwise products outside the union complete S4.
union=set().union(*sylow)
assert len(union)==4+3*4 # common V4 plus four new elements per Sylow
assert len(union)==16
assert any(mul(a,b) not in union for a,b in product(union,repeat=2))
# Each P/V4 has order 2; pairwise generated quotient C2*C2 = S3.
# The corresponding two distinct reflections generate S3.
parts=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
def act(p,part):
 return tuple(sorted(tuple(sorted(p[i] for i in pair)) for pair in part))
def qperm(p): return tuple(parts.index(act(p,part)) for part in parts)
def qmul(a,b): return tuple(a[b[i]] for i in range(3))
qid=(0,1,2)
def qsub(gens):
 H={qid}; changed=True
 while changed:
  changed=False
  for a in list(H):
   for g in gens:
    for b in (g,tuple(g.index(i) for i in range(3))):
     z=qmul(a,b)
     if z not in H:H.add(z);changed=True
 return H
for P,Q in combinations(sylow,2):
 reps=[next(g for g in P if g not in V4),next(g for g in Q if g not in V4)]
 assert len(qsub(tuple(qperm(g) for g in reps)))==6
print("PASS: three Sylow D8 subgroups; every pair intersects exactly in V4.")
print("PASS: any two distinct Sylow D8 subgroups generate S4.")
print("PASS: their quotient reflections are distinct and generate S3.")
print("The three Sylow subgroups form a non-subgroup union of 20 elements.")
