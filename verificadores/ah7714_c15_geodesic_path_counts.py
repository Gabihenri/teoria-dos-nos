#!/usr/bin/env python3
"""AH.7.714-C15: geodesic path counts in quotient spanning trees."""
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

def tree_data(edges):
    adj={v:set() for v in V}
    for e in edges:
        u,v=tuple(e); adj[u].add(v); adj[v].add(u)
    seen=set(); stack=[V[0]]
    while stack:
        u=stack.pop()
        if u not in seen:
            seen.add(u); stack.extend(adj[u]-seen)
    if len(seen)!=6: return None
    result={}
    for source in V:
        dist={source:0}; count={source:1}; q=[source]
        for u in q:
            for w in adj[u]:
                if w not in dist:
                    dist[w]=dist[u]+1; count[w]=count[u]; q.append(w)
                elif dist[w]==dist[u]+1:
                    count[w]+=count[u]
        result[source]=(dist,count)
    return result

trees=[]
for chosen in itertools.combinations(E,5):
    d=tree_data(chosen)
    if d is not None: trees.append((frozenset(chosen),d))
assert len(trees)==15

path_count_hist=Counter()
pair_profiles=Counter()
all_observations=0
for edges,data in trees:
    hist=Counter()
    for u,v in PAIRS:
        dist,count=data[u]
        n=count[v]
        hist[n]+=1
        pair_profiles[(u,v,n)]+=1
        all_observations+=1
    assert sum(hist.values())==15
    path_count_hist[tuple(sorted(hist.items()))]+=1
    mapped=frozenset(frozenset(SWAP[x] for x in e) for e in edges)
    target=next(dd for ee,dd in trees if ee==mapped)
    for u,v in PAIRS:
        du,cu=data[u]; a,b=SWAP[u],SWAP[v]
        dt,ct=target[a]
        assert du[v]==dt[b]
        assert cu[v]==ct[b]

assert all_observations==225
assert all(n==1 for _,data in trees for u,v in PAIRS for n in [data[u][1][v]])
print("spanning_trees",len(trees))
print("pair_tree_observations",all_observations)
print("geodesic_count_histogram",sorted(Counter(n for _,data in trees for u,v in PAIRS for n in [data[u][1][v]]).items()))
print("per_tree_geodesic_count_profiles",sorted(path_count_hist.items()))
print("automorphism_preserves_geodesic_counts",True)
print("AH.714 PASS: geodesic path counts verified for all 225 pair-tree observations.")
print("Scope: finite quotient trees only; no topological conclusion.")
