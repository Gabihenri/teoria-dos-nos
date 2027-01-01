#!/usr/bin/env python3
"""AH.7.709-C15: pair-distance distributions in quotient spanning trees."""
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

def distances(edges):
    adj={v:set() for v in V}
    for edge in edges:
        u,v=tuple(edge); adj[u].add(v); adj[v].add(u)
    seen=set(); stack=[V[0]]
    while stack:
        u=stack.pop()
        if u not in seen:
            seen.add(u); stack.extend(adj[u]-seen)
    if len(seen)!=len(V): return None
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

aggregate=Counter()
per_tree=Counter()
pair_distance=Counter()
for edges,d in trees:
    hist=Counter(d[u][v] for u,v in PAIRS)
    assert sum(hist.values())==15
    aggregate.update(hist)
    per_tree[tuple(sorted(hist.items()))]+=1
    for u,v in PAIRS:
        pair_distance[(u,v,d[u][v])]+=1

assert sum(aggregate.values())==225
assert sum(pair_distance.values())==225
for edges,d in trees:
    mapped=frozenset(frozenset(SWAP[x] for x in e) for e in edges)
    target=next((dd for ee,dd in trees if ee==mapped),None)
    assert target is not None
    for u,v in PAIRS:
        a,b=SWAP[u],SWAP[v]
        assert d[u][v]==target[a][b]

print("spanning_trees",len(trees))
print("all_unordered_pair_observations",sum(aggregate.values()))
print("aggregate_distance_histogram",sorted(aggregate.items()))
print("per_tree_histogram_classes",sorted(per_tree.items()))
print("pair_distance_counts")
for u,v in PAIRS:
    print(u,v,[(k,pair_distance[(u,v,k)]) for k in sorted({d[u][v] for _,d in trees})])
print("automorphism_distance_equivariance",True)
print("AH.709 PASS: all-pairs distances verified across all 15 quotient spanning trees.")
print("Scope: metric invariants of the finite quotient graph only; no topological conclusion.")
