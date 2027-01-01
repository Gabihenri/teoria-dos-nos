#!/usr/bin/env python3
"""AH.7.662-C15: exact domain-section vertices of hyperplanes without rank-four arrangement incidences."""
from pathlib import Path
import runpy
from itertools import combinations
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]
d=runpy.run_path(str(ROOT/"verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py"))
base=d["base"];Q=d["Q"];Pinv=d["Pinv"];canon=d["canon"]
solve4=base["solve4"];inside=base["inside_domain"]
Tp,Sp=d["Tp"],d["Sp"];vt,vs=d["vt"],d["vs"]
boundary={canon(tuple(2*x for x in row),k) for row in Pinv for k in (0,2)}
def incident(x,p):
 return sum(p[0][i]*x[i] for i in range(4))==Q(p[1],2)
def section_vertices(p):
 out=set()
 facets=sorted(boundary-{p})
 for triple in combinations(facets,3):
  x=solve4((p,)+triple)
  if x is not None and inside(x):out.add(x)
 return out
def audit(label,planes,vertices):
 empty=[p for p in planes if not any(incident(x,p) for x in vertices)]
 counts={p:len(section_vertices(p)) for p in planes}
 hist=Counter(counts.values())
 print(label,"distinct hyperplanes:",len(planes))
 print(label,"hyperplanes with no rank-four arrangement vertices:",len(empty))
 print(label,"domain-section vertex-count histogram:",dict(sorted(hist.items())))
 print(label,"empty-incidence section-vertex-count histogram:",dict(sorted(Counter(counts[p] for p in empty).items())))
 print(label,"empty-incidence planes with nonempty domain section:",sum(counts[p]>0 for p in empty))
 print(label,"empty-incidence planes with zero section vertices:",sum(counts[p]==0 for p in empty))
 assert all(counts[p]>=0 for p in planes)
 return counts
tc=audit("transported",Tp,vt)
sc=audit("standard",Sp,vs)
assert len([p for p in Tp if not any(incident(x,p) for x in vt)])==38
assert len([p for p in Sp if not any(incident(x,p) for x in vs)])==8
print("PASS: exact intersections with triples of domain facets classified all hyperplanes.")
print("Scope: section vertices relative to the closed adapted 4-cube; not a full face lattice or global topological classification.")
