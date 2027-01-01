#!/usr/bin/env python3
"""AH.7.723-C15: intrinsic symmetries of maximum-edge-load subgraphs."""
import itertools
from collections import Counter

V=("C0","C1","C2","S0","S1","S2")
E=(
 frozenset(("C0","S0")), frozenset(("C0","S1")), frozenset(("C0","S2")),
 frozenset(("C1","S1")), frozenset(("C1","S2")),
 frozenset(("C2","S0")), frozenset(("C2","S2")),
)
SWAP={"C0":"C0","C1":"C2","C2":"C1","S0":"S1","S1":"S0","S2":"S2"}

def connected(chosen):
    adj={v:set() for v in V}
    for e in chosen:
        u,v=tuple(e); adj[u].add(v); adj[v].add(u)
    seen=set(); stack=[V[0]]
    while stack:
        u=stack.pop()
        if u not in seen:
            seen.add(u); stack.extend(adj[u]-seen)
    return len(seen)==6

def component_load(tree, removed_edge):
    adj={v:set() for v in V}
    for e in tree:
        if e==removed_edge: continue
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
    return sum(sizes[i]*sizes[j] for i in range(len(sizes)) for j in range(i+1,len(sizes)))

def vertex_load(tree, removed):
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

def local_aut_order(edges, marked):
    support=sorted(set(x for e in edges for x in e))
    count=0
    for image in itertools.permutations(support):
        p=dict(zip(support,image))
        if {frozenset(p[x] for x in e) for e in edges}==set(edges) and {p[x] for x in marked}==set(marked):
            count+=1
    return count

def max_subgraph(tree):
    el={e:component_load(tree,e) for e in tree}
    vl={v:vertex_load(tree,v) for v in V}
    me=max(el.values()); mv=max(vl.values())
    edges=frozenset(e for e,x in el.items() if x==me)
    marked=frozenset(v for v,x in vl.items() if x==mv)
    support=frozenset(x for e in edges for x in e)
    local_order=local_aut_order(edges,marked)
    return edges,marked,support,me,mv,local_order

trees=[frozenset(c) for c in itertools.combinations(E,5) if connected(c)]
assert len(trees)==15
seen=set(); orbit_data=[]; orbit_sizes=Counter(); signatures=Counter()
for tree in trees:
    if tree in seen: continue
    image=frozenset(frozenset(SWAP[x] for x in e) for e in tree)
    assert image in trees
    orbit=tuple(dict.fromkeys((tree,image)))
    seen.update(orbit); orbit_sizes[len(orbit)]+=1
    data=max_subgraph(tree)
    ed,marked,support,me,mv,local_order=data
    shape=(len(support),len(ed),local_order,len(marked),me,mv)
    signatures[shape]+=1
    # Check the global involution transports the complete marked subgraph.
    target=max_subgraph(image)
    med=frozenset(frozenset(SWAP[x] for x in e) for e in ed)
    mmarked=frozenset(SWAP[x] for x in marked)
    assert target[0]==med and target[1]==mmarked
    assert target[5]==local_order
    for other in orbit:
        od=max_subgraph(other)
        assert (len(od[2]),len(od[0]),od[5],len(od[1]),od[3],od[4])==shape
    orbit_data.append((len(orbit),shape,ed,marked))

assert len(seen)==15 and len(orbit_data)==9
assert sum(orbit_sizes.values())==9
print("spanning_trees",len(trees))
print("global_tree_orbits",len(orbit_data),"orbit_size_distribution",sorted(orbit_sizes.items()))
print("max_subgraph_intrinsic_symmetry_classes")
for sig,n in sorted(signatures.items()): print(sig,n)
print("orbit_representatives")
for i,(size,sig,edges,marked) in enumerate(orbit_data,1):
    print(i,"orbit_size",size,"signature",sig,
          "edges",sorted(tuple(sorted(e)) for e in edges),
          "marked_max_vertices",sorted(marked))
print("AH.723 PASS: intrinsic marked-subgraph symmetries and global orbit classes verified.")
print("Scope: finite quotient spanning-tree metric only; no topological conclusion.")
