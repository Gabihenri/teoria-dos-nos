#!/usr/bin/env python3
"""AH.7.722-C15: structure of the subgraph formed by maximum-load edges."""
import itertools
from collections import Counter

V=("C0","C1","C2","S0","S1","S2")
E=(
 frozenset(("C0","S0")), frozenset(("C0","S1")), frozenset(("C0","S2")),
 frozenset(("C1","S1")), frozenset(("C1","S2")),
 frozenset(("C2","S0")), frozenset(("C2","S2")),
)
SWAP={"C0":"C0","C1":"C2","C2":"C1","S0":"S1","S1":"S0","S2":"S2"}

def comps(vertices, edges):
    adj={v:set() for v in vertices}
    for e in edges:
        u,v=tuple(e); adj[u].add(v); adj[v].add(u)
    seen=set(); sizes=[]
    for root in vertices:
        if root in seen: continue
        stack=[root]; seen.add(root); n=0
        while stack:
            u=stack.pop(); n+=1
            for w in adj[u]-seen:
                seen.add(w); stack.append(w)
        sizes.append(n)
    return sorted(sizes)

def edge_load(tree,removed):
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
    return sum(sizes[i]*sizes[j] for i in range(len(sizes)) for j in range(i+1,len(sizes)))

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

def connected_tree(chosen):
    adj={v:set() for v in V}
    for e in chosen:
        u,v=tuple(e); adj[u].add(v); adj[v].add(u)
    seen=set(); stack=[V[0]]
    while stack:
        u=stack.pop()
        if u not in seen:
            seen.add(u); stack.extend(adj[u]-seen)
    return len(seen)==6

trees=[frozenset(c) for c in itertools.combinations(E,5) if connected_tree(c)]
assert len(trees)==15
classes=Counter(); records=[]
for tree in trees:
    el={e:edge_load(tree,e) for e in tree}; vl={v:vertex_load(tree,v) for v in V}
    me=max(el.values()); mv=max(vl.values())
    max_edges=frozenset(e for e,x in el.items() if x==me)
    max_vertices=frozenset(v for v,x in vl.items() if x==mv)
    support=frozenset(x for e in max_edges for x in e)
    cc=comps(support,max_edges)
    degrees={v:sum(v in e for e in max_edges) for v in support}
    cycles=len(max_edges)-len(support)+len(cc)
    incidence=sum(v in e for e in max_edges for v in max_vertices)
    signature=(len(support),len(max_edges),tuple(cc),tuple(sorted(Counter(degrees.values()).items())),cycles,len(max_vertices),incidence)
    classes[signature]+=1; records.append((tree,signature,max_edges,max_vertices))
    mapped=frozenset(frozenset(SWAP[x] for x in e) for e in tree)
    target=next(x for x in records if x[0]==mapped) if any(x[0]==mapped for x in records) else None
    # Equivariance checked directly by transforming the maximizer data.
    mel=frozenset(frozenset(SWAP[x] for x in e) for e in max_edges)
    mvl=frozenset(SWAP[x] for x in max_vertices)
    tel={e:edge_load(mapped,e) for e in mapped}; tvl={v:vertex_load(mapped,v) for v in V}
    assert mel==frozenset(e for e,x in tel.items() if x==max(tel.values()))
    assert mvl==frozenset(v for v,x in tvl.items() if x==max(tvl.values()))
    assert incidence==sum(v in e for e in mel for v in mvl)

assert sum(classes.values())==15
print("spanning_trees",len(trees))
print("maximizer_edge_subgraph_classes")
for sig,n in sorted(classes.items()): print(sig,n)
print("cycle_rank_distribution",sorted(Counter(sig[4] for sig,n in classes.items() for _ in range(n)).items()))
print("component_count_distribution",sorted(Counter(len(sig[2]) for sig,n in classes.items() for _ in range(n)).items()))
print("AH.722 PASS: maximum-edge subgraphs and vertex-marked incidences verified.")
print("Scope: finite quotient spanning-tree metric only; no topological conclusion.")
