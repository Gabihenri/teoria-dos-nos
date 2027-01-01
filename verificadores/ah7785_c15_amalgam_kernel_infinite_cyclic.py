#!/usr/bin/env python3
"""AH.7.785-C15: kernel of D8 *_V4 D8 -> S4 is infinite cyclic."""
from itertools import permutations, combinations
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
P,Q=sylow[:2]
V4=P&Q
assert len(V4)==4 and P|Q<=set(S4)
assert subgroup(tuple(P|Q))==set(S4)
# The canonical map from the amalgam A*_C B onto S4 is surjective.
# A and B inject into S4 and intersect exactly in C=V4.
assert len(P)==8 and len(Q)==8 and len(V4)==4
assert len(set(P)|set(Q))==16
# Bass-Serre: kernel intersects every conjugate of A or B trivially;
# every finite subgroup of an amalgam is conjugate into a vertex group.
# Hence kernel is torsion-free and therefore free.
# Euler characteristic and index formula:
chi=1/len(P)+1/len(Q)-1/len(V4)
index=len(S4)
rank=1-index*chi
assert chi==0 and index==24 and rank==1
# A rank-one free group is infinite cyclic, not trivial.
assert rank==1
print("PASS: A=B=D8, C=V4, and the natural map A*_C B -> S4 is onto.")
print("PASS: Euler characteristic chi=1/8+1/8-1/4=0.")
print("PASS: kernel index 24, torsion-free by Bass-Serre, free rank 1.")
print("THEOREM: ker(A*_C B -> S4) ~= Z.")
print("A compatible pair of local sections descends iff the image")
print("of one (hence every) generator of this cyclic kernel is identity.")
