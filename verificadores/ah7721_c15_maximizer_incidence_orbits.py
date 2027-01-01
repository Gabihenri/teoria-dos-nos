#!/usr/bin/env python3
"""AH.7.721-C15: automorphism orbits and stabilizers of maximizer-incidence signatures."""
import itertools
from collections import Counter

V=("C0","C1","C2","S0","S1","S2")
E=(
 frozenset(("C0","S0")), frozenset(("C0","S1")), frozenset(("C0","S2")),
 frozenset(("C1","S1")), frozenset(("C1","S2")),
 frozenset(("C2","S0")), frozenset(("C2","S2")),
)
SWAP={"C0":"C0","C1":"C2","C2":"C1","S0":"S1","S1":"S0","S2":"S2"}

def load_after_edge(tree, removed):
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

def load_after_vertex(tree, removed):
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

def image_tree(tree):
    return frozenset(frozenset(SWAP[x] for x in e) for e in tree)

def signature(tree):
    el={e:load_after_edge(tree,e) for e in tree}
    vl={v:load_after_vertex(tree,v) for v in V}
    me=max(el.values()); mv=max(vl.values())
    max_edges=frozenset(e for e,x in el.items() if x==me)
    max_vertices=frozenset(v for v,x in vl.items() if x==mv)
    incidence=frozenset((e,v) for e in max_edges for v in max_vertices if v in e)
    return me,mv,max_edges,max_vertices,incidence

trees=[frozenset(c) for c in itertools.combinations(E,5) if connected_tree(c)]
assert len(trees)==15
tree_set=set(trees)
seen=set(); orbits=[]; fixed=0
for tree in trees:
    if tree in seen: continue
    image=image_tree(tree)
    assert image in tree_set
    orbit=tuple(sorted((tree,image),key=lambda t:tuple(sorted(tuple(sorted(e)) for e in t))))
    orbit=tuple(dict.fromkeys(orbit))
    seen.update(orbit); orbits.append(orbit)
    if len(orbit)==1: fixed+=1
assert len(seen)==15
assert sum(map(len,orbits))==15

orbit_sizes=Counter(map(len,orbits))
stabilizers=Counter(2//len(o) for o in orbits)
signature_orbits=Counter()
for orbit in orbits:
    sigs=[signature(t) for t in orbit]
    # Normalize each signature through the group action; orbit members must correspond.
    for t,sig in zip(orbit,sigs):
        me,mv,edges,vertices,incidence=sig
        mapped_edges=frozenset(frozenset(SWAP[x] for x in e) for e in edges)
        mapped_vertices=frozenset(SWAP[v] for v in vertices)
        mapped_incidence=frozenset((frozenset(SWAP[x] for x in e),SWAP[v]) for e,v in incidence)
        target=signature(image_tree(t))
        assert target==(me,mv,mapped_edges,mapped_vertices,mapped_incidence)
    signature_orbits[(len(orbit),sigs[0][0],sigs[0][1],len(sigs[0][2]),len(sigs[0][3]),len(sigs[0][4]))]+=1

print("spanning_trees",len(trees))
print("tree_orbit_count",len(orbits))
print("orbit_size_distribution",sorted(orbit_sizes.items()))
print("stabilizer_order_distribution",sorted(stabilizers.items()))
print("fixed_trees",fixed)
print("maximizer_signature_orbits",sorted(signature_orbits.items()))
print("orbit_representatives")
for i,o in enumerate(orbits,1):
    s=signature(o[0])
    print(i,"size",len(o),"stabilizer",2//len(o),"edge_max",s[0],"vertex_max",s[1],
          "max_edges",sorted(tuple(sorted(e)) for e in s[2]),
          "max_vertices",sorted(s[3]),"incidences",len(s[4]))
print("AH.721 PASS: tree orbits, stabilizers and maximizer signatures verified.")
print("Scope: finite quotient spanning-tree action only; no topological conclusion.")
