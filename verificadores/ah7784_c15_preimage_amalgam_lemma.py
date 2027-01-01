#!/usr/bin/env python3
"""AH.7.784-C15: preimage-intersection and amalgamated-generation lemma."""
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
V4={e,(1,0,3,2),(2,3,0,1),(3,2,1,0)}
assert all(V4<=P for P in sylow)
for P,Q in combinations(sylow,2):
 assert P&Q==V4
 assert subgroup(tuple(P|Q))==set(S4)
# For any surjection pi:E->S4 with kernel K:
# preimage(P)∩preimage(Q)=preimage(P∩Q)=preimage(V4).
# Also <preimage(P),preimage(Q)> maps onto S4 and contains K,
# hence equals E. This is a formal set-theoretic group argument.
# The local sections agreeing on V4 yield a map from P *_V4 Q;
# descent to S4 additionally requires killing ker(P *_V4 Q -> S4).
print("PASS: P∩Q=V4 and <P,Q>=S4 for each pair of distinct Sylow D8.")
print("LEMMA: for every surjection E->S4, preimages intersect in pi^-1(V4)")
print("and generate E.")
print("CAUTION: compatible local sections define a map from the amalgam")
print("P *_V4 Q; descent requires the amalgam kernel to map trivially.")
