#!/usr/bin/env python3
"""AH.7.720-C15: incidence between maximum-load edges and vertices."""
import itertools
from collections import Counter

V=("C0","C1","C2","S0","S1","S2")
E=(
 frozenset(("C0","S0")), frozenset(("C0","S1")), frozenset(("C0","S2")),
 frozenset(("C1","S1")), frozenset(("C1","S2")),
 frozenset(("C2","S0")), frozenset(("C2","S2")),
)
SWAP={"C0":"C0","C1":"C2","C2":"C1","S0":"S1","S1":"S0","S2":"S2"}

def component_sizes(tree, removed_vertex=None, removed_edge=None):
    adj={v:set() for v in V if v!=removed_vertex}
    for e in tree:
        if e==removed_edge: continue
        u,v=tuple(e)
        if removed_vertex in e: continue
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
    return sorted(sizes)

def load(sizes):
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

joint=Counter()
intersection_sizes=Counter()
incidence_pairs=Counter()
for tree in trees:
    el={e:load(component_sizes(tree,removed_edge=e)) for e in tree}
    vl={v:load(component_sizes(tree,removed_vertex=v)) for v in V}
    em=max(el.values()); vm=max(vl.values())
    max_edges={e for e,x in el.items() if x==em}
    max_vertices={v for v,x in vl.items() if x==vm}
    incident={(e,v) for e in max_edges for v in max_vertices if v in e}
    joint[(em,vm,len(max_edges),len(max_vertices))]+=1
    intersection_sizes[len(incident)]+=1
    incidence_pairs[tuple(sorted((tuple(sorted(e)),v) for e,v in incident))]+=1
    mapped=frozenset(frozenset(SWAP[x] for x in e) for e in tree)
    assert mapped in trees
    mel={frozenset(SWAP[x] for x in e):el[e] for e in tree}
    mvl={SWAP[v]:vl[v] for v in V}
    assert max(mel.values())==em and max(mvl.values())==vm
    assert sum(mel[e]==em and mvl[v]==vm for e in mel for v in V if v in e)==len(incident)

print("spanning_trees",len(trees))
print("joint_edge_vertex_maximum_classes",sorted(joint.items()))
print("number_of_incidences_between_maximizers",sorted(intersection_sizes.items()))
print("maximizer_incidence_patterns",sorted(incidence_pairs.items()))
print("automorphism_equivariance",True)
print("AH.720 PASS: maximum edge/vertex incidence correlation verified.")
print("Scope: finite quotient spanning-tree metric only; no topological conclusion.")
