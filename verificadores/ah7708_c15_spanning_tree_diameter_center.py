#!/usr/bin/env python3
"""AH.7.708-C15: diameter and center distribution of quotient spanning trees."""
import itertools
from collections import Counter

V=["C0","C1","C2","S0","S1","S2"]
E=(
 frozenset(("C0","S0")), frozenset(("C0","S1")), frozenset(("C0","S2")),
 frozenset(("C1","S1")), frozenset(("C1","S2")),
 frozenset(("C2","S0")), frozenset(("C2","S2")),
)
swap={"S0":"S1","S1":"S0","S2":"S2","C0":"C0","C1":"C2","C2":"C1"}

def tree_data(es):
 adj={v:set() for v in V}
 for e in es:
  u,v=tuple(e); adj[u].add(v); adj[v].add(u)
 # Connectedness check
 seen=set(); stack=[V[0]]
 while stack:
  u=stack.pop()
  if u in seen: continue
  seen.add(u); stack.extend(adj[u]-seen)
 if len(seen)!=6: return None
 distances={}
 for root in V:
  d={root:0}; q=[root]
  for u in q:
   for w in adj[u]:
    if w not in d: d[w]=d[u]+1; q.append(w)
  distances[root]=d
 ecc={v:max(distances[v].values()) for v in V}
 diameter=max(ecc.values())
 center=tuple(sorted(v for v in V if ecc[v]==min(ecc.values())))
 return diameter,center,tuple(sorted(ecc.values()))

trees=[]
for c in itertools.combinations(E,5):
 data=tree_data(c)
 if data: trees.append((frozenset(c),data))
assert len(trees)==15
diam=Counter(d[0] for _,d in trees)
centers=Counter((d[0],d[1]) for _,d in trees)
print("spanning_trees",len(trees))
print("diameter_counts",sorted(diam.items()))
print("diameter_center_counts",sorted(centers.items()))
print("center_size_counts",sorted(Counter(len(d[1]) for _,d in trees).items()))
for es,data in trees:
 mapped=frozenset(frozenset(swap[v] for v in e) for e in es)
 other=next(d for e,d in trees if e==mapped)
 assert other[0]==data[0]
 assert tuple(sorted(swap[v] for v in data[1]))==other[1]
assert sum(diam.values())==15
print("AH.708 PASS: diameter and center distributions computed for all 15 trees and equivariant under the automorphism.")
print("Scope: metric properties of finite quotient spanning trees only.")
