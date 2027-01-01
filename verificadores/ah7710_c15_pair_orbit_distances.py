#!/usr/bin/env python3
"""AH.7.710-C15: distance profiles classified by pair orbits."""
import itertools
from collections import Counter

V=("C0","C1","C2","S0","S1","S2")
E=(
 frozenset(("C0","S0")), frozenset(("C0","S1")), frozenset(("C0","S2")),
 frozenset(("C1","S1")), frozenset(("C1","S2")),
 frozenset(("C2","S0")), frozenset(("C2","S2")),
)
SWAP={"C0":"C0","C1":"C2","C2":"C1","S0":"S1","S1":"S0","S2":"S2"}
PAIRS=tuple(itertools.combinations(V,2))

def mapped_pair(pair):
    return tuple(sorted((SWAP[pair[0]],SWAP[pair[1]])))

def pair_orbits():
    unseen=set(PAIRS); result=[]
    while unseen:
        p=min(unseen); orbit=tuple(sorted({p,mapped_pair(p)}))
        result.append(orbit); unseen.difference_update(orbit)
    return tuple(result)

def distances(edges):
    adj={v:set() for v in V}
    for edge in edges:
        u,v=tuple(edge); adj[u].add(v); adj[v].add(u)
    seen=set(); stack=[V[0]]
    while stack:
        u=stack.pop()
        if u not in seen:
            seen.add(u); stack.extend(adj[u]-seen)
    if len(seen)!=6: return None
    result={}
    for root in V:
        d={root:0}; queue=[root]
        for u in queue:
            for w in adj[u]:
                if w not in d:
                    d[w]=d[u]+1; queue.append(w)
        result[root]=d
    return result

trees=[]
for chosen in itertools.combinations(E,5):
    d=distances(chosen)
    if d is not None: trees.append((frozenset(chosen),d))
assert len(trees)==15
orbits=pair_orbits()
assert len(orbits)==9
assert sum(map(len,orbits))==15

for orbit in orbits:
    assert all(mapped_pair(p) in orbit for p in orbit)
    profiles=[]
    for p in orbit:
        profiles.append(tuple(sorted(Counter(d[p[0]][p[1]] for _,d in trees).items())))
    assert len(set(profiles))==1, (orbit,profiles)

print("spanning_trees",len(trees))
print("unordered_pair_orbits",len(orbits))
print("orbit_size_distribution",sorted(Counter(map(len,orbits)).items()))
for i,orbit in enumerate(orbits):
    p=orbit[0]
    hist=Counter(d[p[0]][p[1]] for _,d in trees)
    print("orbit",i+1,"pairs",orbit,"size",len(orbit),"per_pair_distance_histogram",sorted(hist.items()),"observations",15*len(orbit))
print("all_pair_orbit_observations",sum(15*len(o) for o in orbits))
print("AH.710 PASS: nine pair orbits classified; every orbit has a common per-pair distance profile.")
print("Scope: finite quotient spanning-tree metric only; no topological conclusion.")
