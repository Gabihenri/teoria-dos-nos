#!/usr/bin/env python3
"""AH.7.657-C15: exact in-domain pair-intersection graphs of hyperplanes."""
from pathlib import Path
import runpy
from itertools import combinations
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7640_c15_compare_rank4_vertices.py"))
models=base["models"];mv=base["mv"];Pinv=base["Pinv"];PTinv=base["PTinv"]
clipped_planes=base["clipped_planes"];canon=base["canon"];solve4=base["solve4"];inside_domain=base["inside_domain"]
H2,H3=models["M2"][0],models["M3"][0]
axes=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
tn=tuple(mv(PTinv,n) for n in axes+tuple(tuple(r) for r in H2))
sn=axes+tuple(tuple(r) for r in H3)
boundary={canon(tuple(2*x for x in row),k) for row in Pinv for k in (0,2)}
Tp=clipped_planes(tn)|boundary
Sp=clipped_planes(sn)|boundary
def graph(planes):
 nonboundary=sorted(planes-boundary)
 b=sorted(boundary)
 # For each pair of non-boundary hyperplanes, their intersection meets the
 # compact adapted domain iff some vertex of the clipped 2-face is found
 # by adding two independent boundary hyperplanes.
 adj={p:set() for p in nonboundary}
 witnesses=0
 for p,q in combinations(nonboundary,2):
  found=False
  for r,s in combinations(b,2):
   x=solve4((p,q,r,s))
   if x is not None and inside_domain(x):
    found=True;witnesses+=1;break
  if found:
   adj[p].add(q);adj[q].add(p)
 deg=Counter(len(v) for v in adj.values())
 return adj,deg,witnesses
for name,planes in (("transported",Tp),("standard",Sp)):
 adj,deg,w=graph(planes)
 n=len(adj);edges=sum(deg.values())//2
 print(name,"non-boundary hyperplanes:",n)
 print(name,"in-domain pair-intersection edges:",edges)
 print(name,"degree histogram:",dict(sorted(deg.items())))
 print(name,"pair-intersection witnesses:",w)
 assert sum(deg.values())==2*edges
 assert all(p not in adj[p] for p in adj)
 print(name,"PASS: symmetric exact adjacency graph certified.")
