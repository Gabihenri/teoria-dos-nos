#!/usr/bin/env python3
"""AH.7.707-C15: degree profiles of quotient spanning trees."""
import itertools
from collections import Counter

V=["C0","C1","C2","S0","S1","S2"]
E=(
 frozenset(("C0","S0")), frozenset(("C0","S1")), frozenset(("C0","S2")),
 frozenset(("C1","S1")), frozenset(("C1","S2")),
 frozenset(("C2","S0")), frozenset(("C2","S2")),
)
swap={"S0":"S1","S1":"S0","S2":"S2","C0":"C0","C1":"C2","C2":"C1"}

def tree_profile(es):
 adj={v:set() for v in V}
 for e in es:
  u,v=tuple(e); adj[u].add(v); adj[v].add(u)
 seen=set(); stack=[V[0]]
 while stack:
  u=stack.pop()
  if u in seen: continue
  seen.add(u); stack.extend(adj[u]-seen)
 if len(seen)!=len(V) or len(es)!=len(V)-1: return None
 return tuple(sorted((len(adj[v]) for v in V), reverse=True)), adj

trees=[]
for c in itertools.combinations(E,5):
 result=tree_profile(c)
 if result: trees.append((frozenset(c),result[0],result[1]))
assert len(trees)==15
profile_counts=Counter(p for _,p,_ in trees)
print("spanning_trees",len(trees))
print("degree_profile_counts",sorted(profile_counts.items()))
print("profile_total",sum(profile_counts.values()))
assert sum(profile_counts.values())==15
# Confirm profile is invariant under the quotient automorphism.
for edges,profile,_ in trees:
 mapped=frozenset(frozenset(swap[v] for v in e) for e in edges)
 other=next((p for e,p,_ in trees if e==mapped),None)
 assert other==profile
# Also classify each tree by bipartition-side degree sequences.
side_profiles=Counter()
for _,_,adj in trees:
 side_profiles[(tuple(sorted(len(adj[v]) for v in ("C0","C1","C2"))),
                tuple(sorted(len(adj[v]) for v in ("S0","S1","S2"))))]+=1
print("bipartition_degree_profile_counts",sorted(side_profiles.items()))
print("AH.707 PASS: all 15 spanning trees classified; degree profiles invariant under the order-two automorphism.")
print("Scope: degree profiles of spanning trees of the finite quotient graph only.")
