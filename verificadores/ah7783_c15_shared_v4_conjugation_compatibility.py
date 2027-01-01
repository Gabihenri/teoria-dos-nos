#!/usr/bin/env python3
"""AH.7.783-C15: compatible conjugation actions on shared V4."""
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
V4={e,(1,0,3,2),(2,3,0,1),(3,2,1,0)}
nonid=[x for x in V4 if x!=e]
# Use two nonidentity elements as an F2-basis; third is their sum.
a,b=nonid[:2]
assert mul(a,b)==next(x for x in nonid if x not in (a,b))
basis=(a,b)
def coords(v):
 if v==e:return (0,0)
 if v==basis[0]:return (1,0)
 if v==basis[1]:return (0,1)
 if v==mul(*basis):return (1,1)
 raise AssertionError("not in V4")
def conjugation_matrix(g):
 cols=[]
 for v in basis:
  w=mul(mul(g,v),inv(g))
  cols.append(coords(w))
 return ((cols[0][0],cols[1][0]),(cols[0][1],cols[1][1]))
def mm(A,B):
 return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2))%2 for j in range(2)) for i in range(2))
I=((1,0),(0,1))
GL2=set()
for vals in product((0,1), repeat=4):
 A=((vals[0]%2,vals[1]%2),(vals[2]%2,vals[3]%2))
 det=(A[0][0]*A[1][1]+A[0][1]*A[1][0])%2
 if det:GL2.add(A)
assert len(GL2)==6
sylow=[]
for gens in combinations(S4,2):
 H=subgroup(gens)
 if len(H)==8 and H not in sylow:sylow.append(H)
assert len(sylow)==3
actions=[]
for P in sylow:
 assert V4<=P
 reps=[g for g in P if g not in V4]
 matrices={conjugation_matrix(g) for g in reps}
 assert len(matrices)==2
 assert I not in matrices
 nontrivial=next(iter(matrices))
 assert mm(nontrivial,nontrivial)==I
 actions.append(nontrivial)
 assert {conjugation_matrix(g) for g in P}=={I,nontrivial}
# Distinct Sylow restrictions give distinct involutions; any two generate GL2(2).
assert len(set(actions))==3
for A,B in combinations(actions,2):
 generated={I}; changed=True
 while changed:
  changed=False
  for x in list(generated):
   for y in (A,B):
    z=mm(x,y)
    if z not in generated:generated.add(z);changed=True
 assert generated==GL2
# All conjugation maps are compatible restrictions of the same S4 action.
for g,h in product(S4,repeat=2):
 assert conjugation_matrix(mul(g,h))==mm(conjugation_matrix(g),conjugation_matrix(h))
print("PASS: S4 acts on the shared V4 by conjugation through GL(2,2).")
print("PASS: kernel is V4; image is all GL(2,2) of order 6.")
print("PASS: each Sylow D8 restricts to one of three distinct involutions.")
print("PASS: any two distinct local involutions generate the global S3 action.")
