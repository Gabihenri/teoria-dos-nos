#!/usr/bin/env python3
"""AH.7.788-C15: explicit Bass-Serre cycle word (b a)^3."""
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
  for x in list(H):
   for g in gens:
    for y in (g,inv(g)):
     z=mul(x,y)
     if z not in H:H.add(z);changed=True
 return H
sylow=[]
for gens in combinations(S4,2):
 H=subgroup(gens)
 if len(H)==8 and H not in sylow:sylow.append(H)
A,B=sylow[:2]; C=A&B
def cosets(H):
 out=[]
 for g in S4:
  X=frozenset(mul(g,h) for h in H)
  if X not in out:out.append(X)
 return out
VA,VB,EC=cosets(A),cosets(B),cosets(C)
edges=[]
for X in EC:
 g=min(X)
 u=frozenset(mul(g,h) for h in A)
 v=frozenset(mul(g,h) for h in B)
 edges.append((VA.index(u),VB.index(v),X,g))
assert [(u,v) for u,v,_,_ in edges]==[(0,0),(0,1),(1,0),(1,2),(2,1),(2,2)]
# Unique cycle: e5 -> e3 -> e2 -> e0 -> e1 -> e4 -> e5.
cycle=[5,3,2,0,1,4]
trans=[]
for i,j in zip(cycle,cycle[1:]+cycle[:1]):
 g,h=edges[i][3],edges[j][3]
 trans.append(mul(inv(g),h))
# Consecutive edge pairs share B,A,B,A,B,A, respectively.
b,a,b2,a2,b3,a3=trans
assert b==b2==b3==(0,2,1,3)  # transposition (1 2), in B
assert a==a2==a3==(0,1,3,2)  # transposition (2 3), in A
assert b in B and a in A and b not in C and a not in C
assert order(a)==order(b)==2
ba=mul(b,a)
assert ba==(0,2,3,1) and order(ba)==3
word=e
for _ in range(3): word=mul(word,mul(b,a))
assert word==e
# The word is reduced in A *_C B: six alternating syllables,
# none of a,b lies in C. By the normal form theorem it is nontrivial.
assert all(x not in C for x in (a,b))
print("PASS: deterministic cycle transitions are b,a,b,a,b,a.")
print("A-word generator: (b a)^3, with a=(2 3) in A and b=(1 2) in B.")
print("PASS: a,b have order 2, lie outside C=V4, and ba has order 3 in S4.")
print("PASS: (b a)^3=1 in S4, but is reduced and nontrivial in A *_C B.")
print("THEOREM: this explicit reduced word generates ker(A *_C B -> S4),")
print("up to inversion and conjugacy.")
