#!/usr/bin/env python3
"""AH.7.706-C15: edge participation in all quotient spanning trees."""
import itertools
from collections import Counter

V=["C0","C1","C2","S0","S1","S2"]
E=(
 frozenset(("C0","S0")), frozenset(("C0","S1")), frozenset(("C0","S2")),
 frozenset(("C1","S1")), frozenset(("C1","S2")),
 frozenset(("C2","S0")), frozenset(("C2","S2")),
)
swap={"S0":"S1","S1":"S0","S2":"S2","C0":"C0","C1":"C2","C2":"C1"}

def is_tree(edges):
 adj={v:set() for v in V}
 for e in edges:
  u,v=tuple(e); adj[u].add(v); adj[v].add(u)
 seen=set(); stack=[V[0]]
 while stack:
  u=stack.pop()
  if u in seen: continue
  seen.add(u); stack.extend(adj[u]-seen)
 return len(seen)==6 and len(edges)==5

trees=[frozenset(c) for c in itertools.combinations(E,5) if is_tree(c)]
assert len(trees)==15
counts=Counter(e for t in trees for e in t)
assert sum(counts.values())==75
edge_rows=sorted((tuple(sorted(e)),counts[e]) for e in E)
print("spanning_trees",len(trees))
print("total_tree_edge_incidences",sum(counts.values()))
print("edge_participation",edge_rows)
# Automorphism-related edges must have equal participation.
for e in E:
 image=frozenset(swap[v] for v in e)
 assert counts[e]==counts[image]
print("participation_orbit_values",sorted(set(counts.values())))
print("AH.706 PASS: all 15 spanning trees enumerated; edge counts sum to 75 and respect AH.703 symmetry.")
print("Scope: edge participation in spanning trees of the finite quotient graph only.")
