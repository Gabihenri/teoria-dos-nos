#!/usr/bin/env python3
"""AH.7.705-C15: spanning-tree orbits under quotient automorphisms."""
import itertools

V = ["C0", "C1", "C2", "S0", "S1", "S2"]
E = [
    ("C0", "S0"), ("C0", "S1"), ("C0", "S2"),
    ("C1", "S1"), ("C1", "S2"),
    ("C2", "S0"), ("C2", "S2"),
]
E = tuple(frozenset(e) for e in E)
edge_index = {e:i for i,e in enumerate(E)}

def connected_tree(edges):
    adj={v:set() for v in V}
    for e in edges:
        u,v=tuple(e); adj[u].add(v); adj[v].add(u)
    seen=set()
    stack=[V[0]]
    while stack:
        u=stack.pop()
        if u in seen: continue
        seen.add(u); stack.extend(adj[u]-seen)
    return len(seen)==len(V) and len(edges)==len(V)-1

trees=[]
for inds in itertools.combinations(range(len(E)),len(V)-1):
    chosen=frozenset(E[i] for i in inds)
    if connected_tree(chosen):
        trees.append(chosen)
assert len(trees)==15, len(trees)

# The nontrivial bipartition-preserving automorphism from AH.703.
swap={"S0":"S1","S1":"S0","S2":"S2","C0":"C0","C1":"C2","C2":"C1"}
def image(tree):
    return frozenset(frozenset((swap[next(iter(e))],swap[next(iter(e-{next(iter(e))}))])) for e in tree)

remaining=set(trees)
orbits=[]
while remaining:
    t=min(remaining,key=lambda x:tuple(sorted(tuple(sorted(e)) for e in x)))
    o={t,image(t)}
    assert o <= set(trees)
    orbits.append(o)
    remaining-=o
sizes=sorted(len(o) for o in orbits)
fixed=sum(1 for t in trees if image(t)==t)
print("spanning_trees",len(trees))
print("automorphism_group_order",2)
print("fixed_spanning_trees",fixed)
print("tree_orbit_count",len(orbits))
print("tree_orbit_sizes",sizes)
assert sum(sizes)==15
assert sizes==[1,1,1,2,2,2,2,2,2]
assert fixed==3
print("AH.705 PASS: 15 spanning trees split into three fixed trees and six 2-element orbits.")
print("Scope: action on spanning trees of the finite quotient graph only; no topological conclusion.")
