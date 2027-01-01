#!/usr/bin/env python3
"""AH.7.711-C15: Wiener-index distribution of quotient spanning trees."""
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

def distance_matrix(edges):
    adj={v:set() for v in V}
    for edge in edges:
        u,v=tuple(edge); adj[u].add(v); adj[v].add(u)
    seen=set(); stack=[V[0]]
    while stack:
        u=stack.pop()
        if u not in seen:
            seen.add(u); stack.extend(adj[u]-seen)
    if len(seen)!=6: return None
    d={}
    for root in V:
        row={root:0}; q=[root]
        for u in q:
            for w in adj[u]:
                if w not in row:
                    row[w]=row[u]+1; q.append(w)
        d[root]=row
    return d

trees=[]
for chosen in itertools.combinations(E,5):
    d=distance_matrix(chosen)
    if d is not None: trees.append((frozenset(chosen),d))
assert len(trees)==15

wiener=Counter()
for edges,d in trees:
    W=sum(d[u][v] for u,v in PAIRS)
    wiener[W]+=1
    mapped=frozenset(frozenset(SWAP[x] for x in e) for e in edges)
    target=next((dd for ee,dd in trees if ee==mapped),None)
    assert target is not None
    assert sum(target[u][v] for u,v in PAIRS)==W

assert sum(wiener.values())==15
assert sum(W*n for W,n in wiener.items())==sum((1*75+2*68+3*52+4*22+5*8,) )
print("spanning_trees",len(trees))
print("wiener_index_distribution",sorted(wiener.items()))
print("total_wiener_sum",sum(W*n for W,n in wiener.items()))
print("mean_wiener_index",sum(W*n for W,n in wiener.items())/15)
print("automorphism_preserves_wiener_index",True)
print("AH.711 PASS: Wiener index distribution verified across all 15 trees.")
print("Scope: finite quotient tree metric only; no topological conclusion.")
