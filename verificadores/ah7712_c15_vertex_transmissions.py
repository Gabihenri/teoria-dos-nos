#!/usr/bin/env python3
"""AH.7.712-C15: vertex transmissions in quotient spanning trees."""
import itertools
from collections import Counter

V=("C0","C1","C2","S0","S1","S2")
E=(
 frozenset(("C0","S0")), frozenset(("C0","S1")), frozenset(("C0","S2")),
 frozenset(("C1","S1")), frozenset(("C1","S2")),
 frozenset(("C2","S0")), frozenset(("C2","S2")),
)
SWAP={"C0":"C0","C1":"C2","C2":"C1","S0":"S1","S1":"S0","S2":"S2"}

def tree_distances(edges):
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
        d={root:0}; q=[root]
        for u in q:
            for w in adj[u]:
                if w not in d:
                    d[w]=d[u]+1; q.append(w)
        result[root]=d
    return result

trees=[]
for chosen in itertools.combinations(E,5):
    d=tree_distances(chosen)
    if d is not None: trees.append((frozenset(chosen),d))
assert len(trees)==15

transmissions=Counter()
vertex_values={v:[] for v in V}
for edges,d in trees:
    t={v:sum(d[v][w] for w in V if w!=v) for v in V}
    assert sum(t.values())==2*sum(d[u][v] for u,v in itertools.combinations(V,2))
    for v,value in t.items():
        transmissions[(v,value)]+=1
        vertex_values[v].append(value)
    mapped=frozenset(frozenset(SWAP[x] for x in e) for e in edges)
    target=next(dd for ee,dd in trees if ee==mapped)
    for v in V:
        assert t[v]==sum(target[SWAP[v]][SWAP[w]] for w in V if w!=v)

print("spanning_trees",len(trees))
print("transmission_histograms_by_vertex")
for v in V:
    print(v,sorted(Counter(vertex_values[v]).items()),"mean",sum(vertex_values[v])/15)
print("vertex_orbit_equalities")
for a,b in (("C1","C2"),("S0","S1")):
    assert sorted(vertex_values[a])==sorted(vertex_values[b])
    print(a,b,"equal_multisets",True)
print("all_vertex_transmissions",sorted(transmissions.items()))
print("AH.712 PASS: vertex transmissions verified across all 15 trees and under automorphism.")
print("Scope: finite quotient tree metric only; no topological conclusion.")
