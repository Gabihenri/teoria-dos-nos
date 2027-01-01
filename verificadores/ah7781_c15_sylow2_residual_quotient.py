#!/usr/bin/env python3
"""AH.7.781-C15: restriction of the residual S3 quotient to Sylow-2 D8."""
from itertools import permutations, combinations
S4=list(permutations(range(4))); e=(0,1,2,3)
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
     z=mul(a,b)
     if z not in H:H.add(z);changed=True
 return H
# Three pair partitions of four letters.
parts=[((0,1),(2,3)),((0,2),(1,3)),((0,3),(1,2))]
def act_part(p,part):
 return tuple(sorted(tuple(sorted(p[i] for i in pair)) for pair in part))
def quotient(p):
 image=act_part(p,parts[0])
 return parts.index(image)
# Better encode the full permutation action on the three partitions.
def qperm(p):
 return tuple(parts.index(act_part(p,part)) for part in parts)
qidentity=(0,1,2)
def qmul(a,b): return tuple(a[b[i]] for i in range(3))
def qorder(a):
 x=qidentity
 for n in range(1,7):
  x=qmul(x,a)
  if x==qidentity:return n
Q={qperm(p) for p in S4}
assert len(Q)==6
V4={e,(1,0,3,2),(2,3,0,1),(3,2,1,0)}
assert len(V4)==4 and all(mul(a,b) in V4 for a in V4 for b in V4)
assert all(mul(mul(g,v),inv(g)) in V4 for g in S4 for v in V4)
sylow=[]
for gens in combinations(S4,2):
 H=subgroup(gens)
 if len(H)==8 and H not in sylow:sylow.append(H)
assert len(sylow)==3
for H in sylow:
 assert V4<=H
 image={qperm(g) for g in H}
 assert len(image)==2
 assert len(H.intersection(V4))==4
 # The quotient is one of the three reflection C2 subgroups in S3.
 assert all(qorder(q)==1 or qorder(q)==2 for q in image)
 # A representative outside V4 maps to the nontrivial reflection.
 g=next(x for x in H if x not in V4)
 assert qperm(g)!=qperm(e) and qorder(qperm(g))==2
# The three Sylow subgroups map onto the three distinct C2 subgroups.
images=[frozenset(qperm(g) for g in H) for H in sylow]
assert len(set(images))==3
print("PASS: each Sylow D8 contains V4 and maps onto a reflection C2 in S3.")
print("PASS: the three Sylow D8 subgroups map onto the three distinct C2 subgroups.")
print("Consequence: the nonzero residual H² class remains detected on each")
print("Sylow restriction, because its quotient reflection restriction is nonzero.")
print("Scope: finite residual quotient only; no conclusion for integral C0.")
