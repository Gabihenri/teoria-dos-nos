#!/usr/bin/env python3
"""AH.7.719-C15: maximum vertex geodesic load profiles."""
import itertools
from collections import Counter

V=("C0","C1","C2","S0","S1","S2")
E=(
 frozenset(("C0","S0")), frozenset(("C0","S1")), frozenset(("C0","S2")),
 frozenset(("C1","S1")), frozenset(("C1","S2")),
 frozenset(("C2","S0")), frozenset(("C2","S2")),
)
SWAP={"C0":"C0","C1":"C2","C2":"C1","S0":"S1","S1":"S0","S2":"S2"}

def vertex_load(tree,removed):
    adj={v:set() for v in V if v!=removed}
    for e in tree:
        u,v=tuple(e)
        if removed not in e:
            adj[u].add(v); adj[v].add(u)
    seen=set(); sizes=[]
    for root in adj:
        if root in seen: continue
        stack=[root]; seen.add(root); n=0
        while stack:
            u=stack.pop(); n+=1
            for w in adj[u]-seen:
                seen.add(w); stack.append(w)
        sizes.append(n)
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
    if len(seen)==6: trees.append(frozenset(chosen))
assert len(trees)==15

maxima=Counter(); multiplicities=Counter(); joint=Counter(); profiles=Counter()
for tree in trees:
    loads={v:vertex_load(tree,v) for v in V}
    maximum=max(loads.values())
    nmax=sum(x==maximum for x in loads.values())
    maxima[maximum]+=1; multiplicities[nmax]+=1; joint[(maximum,nmax)]+=1
    profiles[tuple(sorted(Counter(loads.values()).items()))]+=1
    mapped=frozenset(frozenset(SWAP[x] for x in e) for e in tree)
    assert mapped in trees
    target={v:vertex_load(mapped,v) for v in V}
    assert maximum==max(target.values())
    assert nmax==sum(x==maximum for x in target.values())
    for v in V: assert loads[v]==target[SWAP[v]]

print("spanning_trees",len(trees))
print("maximum_vertex_load_distribution",sorted(maxima.items()))
print("number_of_maximum_load_vertices_distribution",sorted(multiplicities.items()))
print("joint_maximum_and_multiplicity",sorted(joint.items()))
print("distinct_vertex_load_multisets",sorted(profiles.items()))
print("automorphism_preserves_maximum_profile",True)
print("AH.719 PASS: maximum vertex geodesic load profiles verified.")
print("Scope: finite quotient spanning-tree metric only; no topological conclusion.")
