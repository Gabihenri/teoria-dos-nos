#!/usr/bin/env python3
"""AH.7.715-C15: edge geodesic load across quotient spanning trees."""
import itertools
from collections import Counter

V=("C0","C1","C2","S0","S1","S2")
E=(
 frozenset(("C0","S0")), frozenset(("C0","S1")), frozenset(("C0","S2")),
 frozenset(("C1","S1")), frozenset(("C1","S2")),
 frozenset(("C2","S0")), frozenset(("C2","S2")),
)
SWAP={"C0":"C0","C1":"C2","C2":"C1","S0":"S1","S1":"S0","S2":"S2"}

def component_sizes(edges, removed):
    adj={v:set() for v in V}
    for e in edges:
        if e==removed: continue
        u,v=tuple(e); adj[u].add(v); adj[v].add(u)
    seen=set(); sizes=[]
    for root in V:
        if root in seen: continue
        stack=[root]; seen.add(root); n=0
        while stack:
            u=stack.pop(); n+=1
            for w in adj[u]-seen:
                seen.add(w); stack.append(w)
        sizes.append(n)
    return sorted(sizes)

trees=[]
for chosen in itertools.combinations(E,5):
    if len(component_sizes(chosen,frozenset()))==1:
        trees.append(frozenset(chosen))
assert len(trees)==15

load_by_edge={e:[] for e in E}
distribution=Counter()
for tree in trees:
    total=0
    for edge in tree:
        sizes=component_sizes(tree,edge)
        assert len(sizes)==2 and sum(sizes)==6
        load=sizes[0]*sizes[1]
        load_by_edge[edge].append(load)
        distribution[load]+=1
        total+=load
    # Every pair has one geodesic, and its length contributes to the sum of edge loads.
    assert total>=15

for tree in trees:
    mapped=frozenset(frozenset(SWAP[x] for x in edge) for edge in tree)
    assert mapped in trees
    for edge in tree:
        target=frozenset(SWAP[x] for x in edge)
        assert component_sizes(tree,edge)==component_sizes(mapped,target)

print("spanning_trees",len(trees))
print("edge_tree_observations",sum(map(len,load_by_edge.values())))
print("edge_geodesic_load_histogram",sorted(distribution.items()))
print("load_profiles_by_edge")
for edge in sorted(E,key=lambda e:tuple(sorted(e))):
    print(tuple(sorted(edge)),sorted(Counter(load_by_edge[edge]).items()))
print("total_edge_load",sum(distribution[k]*k for k in distribution))
print("automorphism_equivariance",True)
print("AH.715 PASS: edge geodesic loads verified for all tree-edge observations.")
print("Scope: finite quotient tree metric only; no topological conclusion.")
