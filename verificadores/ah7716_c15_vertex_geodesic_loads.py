#!/usr/bin/env python3
"""AH.7.716-C15: vertex geodesic load across quotient spanning trees."""
import itertools
from collections import Counter

V=("C0","C1","C2","S0","S1","S2")
E=(
 frozenset(("C0","S0")), frozenset(("C0","S1")), frozenset(("C0","S2")),
 frozenset(("C1","S1")), frozenset(("C1","S2")),
 frozenset(("C2","S0")), frozenset(("C2","S2")),
)
SWAP={"C0":"C0","C1":"C2","C2":"C1","S0":"S1","S1":"S0","S2":"S2"}

def components_after_vertex(edges, removed):
    adj={v:set() for v in V if v!=removed}
    for e in edges:
        u,v=tuple(e)
        if removed not in e:
            adj[u].add(v); adj[v].add(u)
    seen=set(); sizes=[]
    for root in adj:
        if root in seen: continue
        stack=[root]; seen.add(root); size=0
        while stack:
            u=stack.pop(); size+=1
            for w in adj[u]-seen:
                seen.add(w); stack.append(w)
        sizes.append(size)
    return sorted(sizes)

trees=[]
for chosen in itertools.combinations(E,5):
    # A tree has one component after deleting any vertex for at least one? Test connectedness.
    adj={v:set() for v in V}
    for e in chosen:
        u,v=tuple(e); adj[u].add(v); adj[v].add(u)
    seen=set(); stack=[V[0]]
    while stack:
        u=stack.pop()
        if u not in seen:
            seen.add(u); stack.extend(adj[u]-seen)
    if len(seen)==6: trees.append(frozenset(chosen))
assert len(trees)==15

loads={v:[] for v in V}
for tree in trees:
    for v in V:
        sizes=components_after_vertex(tree,v)
        load=sum(sizes[i]*sizes[j] for i in range(len(sizes)) for j in range(i+1,len(sizes)))
        loads[v].append(load)
    mapped=frozenset(frozenset(SWAP[x] for x in e) for e in tree)
    assert mapped in trees
    for v in V:
        assert components_after_vertex(tree,v)==components_after_vertex(mapped,SWAP[v])

print("spanning_trees",len(trees))
print("vertex_geodesic_load_profiles")
for v in V:
    print(v,sorted(Counter(loads[v]).items()),"total",sum(loads[v]))
print("vertex_orbit_equalities")
for a,b in (("C1","C2"),("S0","S1"),("C0","C0"),("S2","S2")):
    assert sorted(loads[a])==sorted(loads[b])
    print(a,b,True)
print("global_vertex_load_sum",sum(sum(x) for x in loads.values()))
print("AH.716 PASS: vertex geodesic loads verified across all 15 trees.")
print("Scope: finite quotient tree metric only; no topological conclusion.")
