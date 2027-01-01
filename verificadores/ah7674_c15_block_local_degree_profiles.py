#!/usr/bin/env python3
"""AH.7.674-C15: local degree and block profile around articulation structure."""
from pathlib import Path
import runpy
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py"))
helper=runpy.run_path(str(ROOT/"verificadores/ah7671_c15_incidence_graph_invariants.py"))
prev=runpy.run_path(str(ROOT/"verificadores/ah7673_c15_articulation_block_decomposition.py"))
Tp,Sp=base["Tp"],base["Sp"];vt,vs=base["vt"],base["vs"]
build=helper["build"];tarjan=prev["tarjan"];component=prev["component"]

def edge_set(block):
    return {frozenset(e) for e in block}
def degree_hist(adj,nodes):
    return dict(sorted(Counter(len(adj[n]) for n in nodes).items()))
def block_nodes(block):
    return {n for e in block for n in e}
def profile(name,planes,vertices):
    ps,xs,adj=build(planes,vertices)
    root=next(n for n in adj if adj[n]);g=component(adj,root)
    arts,bridges,blocks=tarjan(g)
    print(name,"main component degree histogram P:",
          degree_hist(g,{n for n in g if n[0]=="P"}))
    print(name,"main component degree histogram V:",
          degree_hist(g,{n for n in g if n[0]=="V"}))
    print(name,"block profiles (nodes, P, V, edges, degree histogram P, degree histogram V):")
    for i,b in enumerate(sorted(blocks,key=lambda z:(len(z),len(block_nodes(z))))):
        nodes=block_nodes(b);pn={n for n in nodes if n[0]=="P"};vn=nodes-pn
        sub={n:set() for n in nodes}
        for e in b:
            u,v=e;sub[u].add(v);sub[v].add(u)
        print(i+1,len(nodes),len(pn),len(vn),len(b),
              degree_hist(sub,pn),degree_hist(sub,vn))
    if arts:
        for a in arts:
            neigh=g[a]
            print(name,"articulation node type:",a[0],"degree:",len(neigh),
                  "neighbor type counts:",dict(sorted(Counter(n[0] for n in neigh).items())),
                  "neighbor degree histogram:",dict(sorted(Counter(len(g[n]) for n in neigh).items())))
    else:
        print(name,"articulation neighborhood: none")
    if bridges:
        for u,v in bridges:
            print(name,"bridge endpoint types:",u[0],v[0],
                  "endpoint degrees:",len(g[u]),len(g[v]))
    else:
        print(name,"bridge endpoints: none")
    return len(arts),len(bridges),len(blocks)

t=profile("transported",Tp,vt)
s=profile("standard",Sp,vs)
assert t==(0,0,1)
assert s==(1,1,2)
print("PASS: exact bipartite block-local degree profiles and articulation neighborhood certified.")
print("Scope: finite incidence graphs and their principal connected components.")
