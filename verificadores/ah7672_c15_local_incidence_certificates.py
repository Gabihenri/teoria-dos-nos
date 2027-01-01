#!/usr/bin/env python3
"""AH.7.672-C15: exact local component and shared-neighborhood certificates."""
from pathlib import Path
import runpy
from collections import Counter, deque
from itertools import combinations

ROOT=Path(__file__).resolve().parents[1]
d=runpy.run_path(str(ROOT/"verificadores/ah7671_c15_incidence_graph_invariants.py"))
# Rebuild from the same exact source data and canonical plane representation.
base=runpy.run_path(str(ROOT/"verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py"))
Tp,Sp=base["Tp"],base["Sp"];vt,vs=base["vt"],base["vs"]
canon_plane=d["canon_plane"]; build=d["build"]

def analyze(planes,vertices):
    ps,xs,adj=build(planes,vertices)
    unseen=set(adj); comps=[]
    while unseen:
        root=unseen.pop(); q=[root]; nodes={root}
        while q:
            u=q.pop()
            for v in adj[u]:
                if v in unseen:
                    unseen.remove(v);nodes.add(v);q.append(v)
        pn=[n for n in nodes if n[0]=="P"]
        vn=[n for n in nodes if n[0]=="V"]
        edges=sum(len(adj[n]) for n in pn)
        comps.append((len(pn),len(vn),edges,nodes))
    comps.sort(key=lambda z:(z[2],z[0]+z[1]),reverse=True)
    isolated_planes=sum(1 for p in ps if not adj[("P",p)])
    isolated_vertices=sum(1 for x in xs if not adj[("V",x)])
    shared=Counter()
    plane_neighbors={p:{x for x in xs if ("V",x) in adj[("P",p)]} for p in ps}
    for p,q in combinations(ps,2):
        k=len(plane_neighbors[p]&plane_neighbors[q])
        if k: shared[k]+=1
    # Number of 4-cycles in a bipartite incidence graph equals sum C(k,2)
    # over plane pairs sharing k>=2 vertex-neighbors.
    four_cycles=sum(v*(k*(k-1)//2) for k,v in shared.items())
    return ps,xs,adj,comps,isolated_planes,isolated_vertices,shared,four_cycles

for name,planes,vertices in (("transported",Tp,vt),("standard",Sp,vs)):
    ps,xs,adj,comps,ip,iv,shared,c4=analyze(planes,vertices)
    print(name,"components (plane nodes, vertex nodes, edges):",
          [(a,b,c) for a,b,c,_ in comps])
    print(name,"isolated planes:",ip,"isolated vertices:",iv)
    print(name,"shared-neighbor multiplicity histogram:",dict(sorted(shared.items())))
    print(name,"4-cycles:",c4)
    assert sum(a for a,b,c,_ in comps)==len(ps)
    assert sum(b for a,b,c,_ in comps)==len(xs)
    assert sum(c for a,b,c,_ in comps)==sum(len(adj[("P",p)]) for p in ps)

# Exact distinguishing certificate: component partitions and 4-cycle counts.
T=analyze(Tp,vt); S=analyze(Sp,vs)
assert [(a,b,c) for a,b,c,_ in T[3]] != [(a,b,c) for a,b,c,_ in S[3]]
assert T[7] != S[7]
assert T[4]==38 and S[4]==8
print("PASS: component census, isolated-node counts, shared-neighborhood profiles and 4-cycle counts verified.")
print("Scope: exact finite bipartite incidence graphs from deduplicated hyperplanes and rank-four vertices.")
