#!/usr/bin/env python3
"""AH.7.713-C15: eccentricity and center profiles of quotient spanning trees."""
import itertools
from collections import Counter

V=("C0","C1","C2","S0","S1","S2")
E=(
 frozenset(("C0","S0")), frozenset(("C0","S1")), frozenset(("C0","S2")),
 frozenset(("C1","S1")), frozenset(("C1","S2")),
 frozenset(("C2","S0")), frozenset(("C2","S2")),
)
SWAP={"C0":"C0","C1":"C2","C2":"C1","S0":"S1","S1":"S0","S2":"S2"}

def data(edges):
    adj={v:set() for v in V}
    for e in edges:
        u,v=tuple(e); adj[u].add(v); adj[v].add(u)
    seen=set(); q=[V[0]]
    for u in q:
        if u not in seen:
            seen.add(u); q.extend(adj[u]-seen)
    if len(seen)!=6: return None
    dist={}
    for root in V:
        d={root:0}; q=[root]
        for u in q:
            for w in adj[u]:
                if w not in d:
                    d[w]=d[u]+1; q.append(w)
        dist[root]=d
    ecc={v:max(dist[v].values()) for v in V}
    radius=min(ecc.values())
    center=tuple(sorted(v for v in V if ecc[v]==radius))
    return ecc,radius,center

trees=[]
for chosen in itertools.combinations(E,5):
    d=data(chosen)
    if d: trees.append((frozenset(chosen),d))
assert len(trees)==15
ecc_by_vertex={v:Counter() for v in V}
radius_counts=Counter()
center_orbits=Counter()
profile_counts=Counter()
for edges,(ecc,radius,center) in trees:
    radius_counts[radius]+=1
    center_orbits[tuple(sorted(center))]+=1
    profile_counts[tuple(sorted(ecc.values()))]+=1
    for v in V: ecc_by_vertex[v][ecc[v]]+=1
    mapped=frozenset(frozenset(SWAP[x] for x in e) for e in edges)
    target=next(dd for ee,dd in trees if ee==mapped)
    tecc,tradius,tcenter=target
    assert tradius==radius
    assert tuple(sorted(SWAP[x] for x in center))==tcenter
    for v in V: assert ecc[v]==tecc[SWAP[v]]
print("spanning_trees",len(trees))
print("radius_distribution",sorted(radius_counts.items()))
print("center_distribution",sorted(center_orbits.items()))
print("eccentricity_profiles",sorted(profile_counts.items()))
print("eccentricity_by_vertex")
for v in V: print(v,sorted(ecc_by_vertex[v].items()))
print("AH.713 PASS: eccentricities, radii, centers and automorphism equivariance verified.")
print("Scope: finite quotient tree metric only; no topological conclusion.")
