#!/usr/bin/env python3
"""AH.7.657-C15: exact in-domain pair-intersection graphs of distinct geometric hyperplanes."""
from pathlib import Path
import runpy
from itertools import combinations
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7640_c15_compare_rank4_vertices.py"))
Q=base["Q"];models=base["models"];mv=base["mv"];Pinv=base["Pinv"];PTinv=base["PTinv"]
clipped_planes=base["clipped_planes"];canon=base["canon"];solve4=base["solve4"];inside_domain=base["inside_domain"]
H2,H3=models["M2"][0],models["M3"][0]
axes=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
tn=tuple(mv(PTinv,n) for n in axes+tuple(tuple(r) for r in H2))
sn=axes+tuple(tuple(r) for r in H3)
boundary={canon(tuple(2*x for x in row),k) for row in Pinv for k in (0,4)}
def key(p):
 n,k=p;n=tuple(Q(x) for x in n);k=Q(k)
 first=next(x for x in n if x)
 return tuple(x/first for x in n),k/(2*first)
def dedup(records):
 out={}
 for p in records:out.setdefault(key(p),p)
 return out
def graph(planes,boundary_records):
 allp=dedup(planes)
 bkeys={key(p) for p in boundary_records}
 nonboundary=[p for k,p in allp.items() if k not in bkeys]
 b=[p for k,p in allp.items() if k in bkeys]
 adj={p:set() for p in nonboundary}
 witnesses=0
 for p,q in combinations(nonboundary,2):
  found=False
  for r,s in combinations(b,2):
   x=solve4((p,q,r,s))
   if x is not None and inside_domain(x):
    found=True;witnesses+=1;break
  if found:adj[p].add(q);adj[q].add(p)
 deg=Counter(len(v) for v in adj.values())
 return allp,adj,deg,witnesses,len(nonboundary),len(b)
for name,normals in (("transported",tn),("standard",sn)):
 planes=clipped_planes(normals)|boundary
 allp,adj,deg,w,nh,nb=graph(planes,boundary)
 edges=sum(len(v) for v in adj.values())//2
 print(name,"raw equation records:",len(planes))
 print(name,"distinct geometric hyperplanes:",len(allp))
 print(name,"distinct non-boundary hyperplanes:",nh)
 print(name,"distinct boundary hyperplanes:",nb)
 print(name,"in-domain pair-intersection edges:",edges)
 print(name,"degree histogram:",dict(sorted(deg.items())))
 print(name,"pair-intersection witnesses:",w)
 assert sum(len(v) for v in adj.values())==2*edges
 assert all(p not in adj[p] for p in adj)
 print(name,"PASS: symmetric exact adjacency graph on deduplicated geometric planes.")
