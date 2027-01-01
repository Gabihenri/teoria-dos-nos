#!/usr/bin/env python3
"""AH.7.673-C15: articulation points, bridges and biconnected blocks."""
from pathlib import Path
import runpy
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py"))
helper=runpy.run_path(str(ROOT/"verificadores/ah7671_c15_incidence_graph_invariants.py"))
Tp,Sp=base["Tp"],base["Sp"];vt,vs=base["vt"],base["vs"]
build=helper["build"]

def tarjan(adj):
    disc={}; low={}; parent={}; arts=set(); bridges=[]; blocks=[]
    clock=0; stack=[]
    def dfs(u):
        nonlocal clock
        clock+=1;disc[u]=low[u]=clock
        children=0
        for v in adj[u]:
            if v not in disc:
                parent[v]=u;children+=1;stack.append((u,v))
                dfs(v);low[u]=min(low[u],low[v])
                if low[v]>=disc[u]:
                    if u in parent or children>1: arts.add(u)
                    block=[]
                    while stack:
                        e=stack.pop();block.append(e)
                        if e==(u,v):break
                    blocks.append(block)
                if low[v]>disc[u]:bridges.append((u,v))
            elif parent.get(u)!=v and disc[v]<disc[u]:
                low[u]=min(low[u],disc[v]);stack.append((u,v))
    for root in adj:
        if root not in disc:
            dfs(root)
            if stack:
                blocks.append(stack[:]);stack.clear()
    return arts,bridges,blocks

def component(adj,start):
    seen={start};q=[start]
    while q:
        u=q.pop()
        for v in adj[u]:
            if v not in seen:seen.add(v);q.append(v)
    return {u:{v for v in adj[u] if v in seen} for u in seen}

for name,planes,vertices in (("transported",Tp,vt),("standard",Sp,vs)):
    ps,xs,adj=build(planes,vertices)
    nonisolated=next(n for n in adj if adj[n])
    g=component(adj,nonisolated)
    arts,bridges,blocks=tarjan(g)
    block_sizes=Counter(len({z for e in b for z in e}) for b in blocks)
    block_edges=Counter(len(b) for b in blocks)
    print(name,"main component nodes:",len(g),"edges:",sum(map(len,g.values()))//2)
    print(name,"articulation vertices:",len(arts),
          "plane-type:",sum(x[0]=="P" for x in arts),
          "vertex-type:",sum(x[0]=="V" for x in arts))
    print(name,"bridges:",len(bridges))
    print(name,"biconnected blocks:",len(blocks))
    print(name,"block vertex-size histogram:",dict(sorted(block_sizes.items())))
    print(name,"block edge-size histogram:",dict(sorted(block_edges.items())))
    print(name,"articulation degrees:",dict(sorted(Counter(len(g[x]) for x in arts).items())))
    assert len(g)==(144 if name=="transported" else 183)
    assert sum(map(len,g.values()))//2==(581 if name=="transported" else 768)
    assert all(len(b)>0 for b in blocks)
    assert set().union(*(set(z for e in b for z in e) for b in blocks))==set(g)
print("PASS: Tarjan articulation, bridge and biconnected-block decomposition completed.")
print("Scope: principal connected component of each finite bipartite incidence graph.")
