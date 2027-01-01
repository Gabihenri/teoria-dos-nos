#!/usr/bin/env python3
"""AH.7.718-C15: maximum edge geodesic load profiles per spanning tree."""
import itertools
from collections import Counter

V=("C0","C1","C2","S0","S1","S2")
E=(
 frozenset(("C0","S0")), frozenset(("C0","S1")), frozenset(("C0","S2")),
 frozenset(("C1","S1")), frozenset(("C1","S2")),
 frozenset(("C2","S0")), frozenset(("C2","S2")),
)
SWAP={"C0":"C0","C1":"C2","C2":"C1","S0":"S1","S1":"S0","S2":"S2"}

def split_sizes(tree,removed):
    adj={v:set() for v in V}
    for e in tree:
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

max_loads=Counter()
max_edge_counts=Counter()
joint=Counter()
edge_profiles=[]
for tree in trees:
    loads={e:split_sizes(tree,e)[0]*split_sizes(tree,e)[1] for e in tree}
    maximum=max(loads.values())
    nmax=sum(value==maximum for value in loads.values())
    max_loads[maximum]+=1
    max_edge_counts[nmax]+=1
    joint[(maximum,nmax)]+=1
    edge_profiles.append(tuple(sorted(Counter(loads.values()).items())))
    mapped=frozenset(frozenset(SWAP[x] for x in e) for e in tree)
    assert mapped in trees
    target={e:split_sizes(mapped,e)[0]*split_sizes(mapped,e)[1] for e in mapped}
    assert maximum==max(target.values()) and nmax==sum(x==maximum for x in target.values())

print("spanning_trees",len(trees))
print("maximum_edge_load_distribution",sorted(max_loads.items()))
print("number_of_maximum_load_edges_distribution",sorted(max_edge_counts.items()))
print("joint_maximum_and_multiplicity",sorted(joint.items()))
print("distinct_edge_load_multisets",sorted(Counter(edge_profiles).items()))
print("automorphism_preserves_maximum_profile",True)
print("AH.718 PASS: maximum edge geodesic load profiles verified.")
print("Scope: finite quotient spanning-tree metric only; no topological conclusion.")
