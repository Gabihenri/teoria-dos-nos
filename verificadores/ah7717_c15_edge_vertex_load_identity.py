#!/usr/bin/env python3
"""AH.7.717-C15: identity relating edge and vertex geodesic loads."""
import itertools
from collections import Counter

V=("C0","C1","C2","S0","S1","S2")
E=(
 frozenset(("C0","S0")), frozenset(("C0","S1")), frozenset(("C0","S2")),
 frozenset(("C1","S1")), frozenset(("C1","S2")),
 frozenset(("C2","S0")), frozenset(("C2","S2")),
)
SWAP={"C0":"C0","C1":"C2","C2":"C1","S0":"S1","S1":"S0","S2":"S2"}

def components(adj, removed_vertices=(), removed_edge=None):
    allowed=[v for v in V if v not in removed_vertices]
    seen=set(); sizes=[]
    for root in allowed:
        if root in seen: continue
        stack=[root]; seen.add(root); size=0
        while stack:
            u=stack.pop(); size+=1
            for w in adj[u]:
                if w in removed_vertices: continue
                edge=frozenset((u,w))
                if edge==removed_edge: continue
                if w not in seen:
                    seen.add(w); stack.append(w)
        sizes.append(size)
    return sizes

def load_from_sizes(sizes):
    return sum(sizes[i]*sizes[j] for i in range(len(sizes)) for j in range(i+1,len(sizes)))

trees=[]
for chosen in itertools.combinations(E,5):
    adj={v:set() for v in V}
    for e in chosen:
        u,v=tuple(e); adj[u].add(v); adj[v].add(u)
    seen=set(); stack=[V[0]]
    while stack:
        u=stack.pop()
        if u not in seen:
            seen.add(u); stack.extend(adj[u]-seen)
    if len(seen)==6: trees.append((frozenset(chosen),adj))
assert len(trees)==15

rows=[]
for tree,adj in trees:
    edge_loads={e:load_from_sizes(components(adj,removed_edge=e)) for e in tree}
    vertex_loads={v:load_from_sizes(components(adj,removed_vertices=(v,))) for v in V}
    edge_total=sum(edge_loads.values())
    vertex_total=sum(vertex_loads.values())
    # Each pair contributes d edges and d-1 internal vertices.
    assert edge_total-vertex_total==15
    assert edge_total==sum(edge_loads.values())
    assert vertex_total==sum(vertex_loads.values())
    rows.append((edge_total,vertex_total))
    mapped=frozenset(frozenset(SWAP[x] for x in e) for e in tree)
    target=next((a for t,a in trees if t==mapped),None)
    assert target is not None
    assert sorted(edge_loads.values())==sorted(
        load_from_sizes(components(target,removed_edge=frozenset(SWAP[x] for x in e)))
        for e in tree
    )
    assert sorted(vertex_loads.values())==sorted(
        load_from_sizes(components(target,removed_vertices=(SWAP[v],)))
        for v in V
    )

edge_hist=Counter(a for a,b in rows)
vertex_hist=Counter(b for a,b in rows)
assert sum(a for a,b in rows)==495
assert sum(b for a,b in rows)==270
assert sum(a-b for a,b in rows)==225
print("spanning_trees",len(trees))
print("per_tree_edge_load_sum_distribution",sorted(edge_hist.items()))
print("per_tree_vertex_load_sum_distribution",sorted(vertex_hist.items()))
print("per_tree_difference_edge_minus_vertex",sorted(Counter(a-b for a,b in rows).items()))
print("global_edge_load_sum",sum(a for a,b in rows))
print("global_vertex_load_sum",sum(b for a,b in rows))
print("global_difference",sum(a-b for a,b in rows))
print("identity_verified_each_tree",True)
print("automorphism_equivariance",True)
print("AH.717 PASS: edge/vertex geodesic-load identity verified.")
print("Scope: finite quotient spanning trees only; no topological conclusion.")
