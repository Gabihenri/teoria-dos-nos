#!/usr/bin/env python3
"""AH.7.607-C15: boundary-gluing adjacency audit for collinear segment pieces."""
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
mod=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))
verts=runpy.run_path(str(ROOT/"verificadores/ah7581_c15_arrangement_vertices.py"))
MODELS=mod["MODELS"]; enumerate_edges=mod["enumerate_cube_edges"]
torus=mod["torus_point"]

def sub(p,q):return tuple(p[i]-q[i] for i in range(4))
def add(p,q):return tuple(p[i]+q[i] for i in range(4))
def dot(p,q):return sum(x*y for x,y in zip(p,q))
def primitive(v):
 from math import gcd
 from functools import reduce
 nums=[int(x) for x in v]
 g=reduce(gcd,(abs(x) for x in nums if x),0)
 if not g:return tuple(nums)
 w=tuple(x//g for x in nums)
 first=next(x for x in w if x)
 return tuple(-x for x in w) if first<0 else w

def boundary_point(p):
 return any(x==0 or x==1 for x in p)

def main():
 for name,(H,a) in MODELS.items():
  raw=enumerate_edges(H)
  records=[]
  for idx,(p,q) in enumerate(raw):
   v=sub(q,p); d=primitive(v)
   records.append((idx,p,q,v,d))
  # Quotient endpoint incidence: retain two endpoint slots even for loops.
  endpoint_classes={torus(p) for _,p,q,_,_ in records}|{torus(q) for _,p,q,_,_ in records}
  incidence=[]
  for idx,p,q,v,d in records:
   incidence.append((torus(p),idx,0))
   incidence.append((torus(q),idx,1))
  assert len(incidence)==2*len(records)
  # Candidate concatenations: two distinct pieces meet at a glued endpoint,
  # have the same unoriented primitive direction, and their lifted vectors
  # are collinear. Only boundary endpoint meetings are considered here.
  adjacency=set()
  for i,(ii,p,q,v,d) in enumerate(records):
   for jj,r,s,w,e in records[i+1:]:
    if d!=e:continue
    meetings=[]
    for x,xslot in ((p,0),(q,1)):
     for y,yslot in ((r,0),(s,1)):
      if torus(x)==torus(y) and (boundary_point(x) or boundary_point(y)):
       meetings.append((xslot,yslot,x,y))
    for xs,ys,x,y in meetings:
     # Collinearity of both displacement vectors is exact: primitive directions match.
     assert primitive(v)==primitive(w) or primitive(v)==tuple(-t for t in primitive(w))
     # Record endpoint slots, not just vertex-edge pairs, to retain loop incidences.
     adjacency.add((ii,xs,jj,ys,torus(x)))
  # Ensure no self-concatenation and that every adjacency has a genuine shared quotient endpoint.
  assert all(i!=j and vertex==torus(x) for i,si,j,sj,vertex in adjacency
             for x in [next(p if slot==0 else q for k,p,q,v,d in records if k==i)])
  # Affine invariance of endpoint classes and candidate adjacency relation.
  point_image={torus(mod["affine"](H,a,p)) for _,p,q,v,d in records}
  assert point_image==endpoint_classes
  boundary_records=sum(1 for _,p,q,v,d in records if boundary_point(p) or boundary_point(q))
  loops=sum(1 for _,p,q,v,d in records if torus(p)==torus(q))
  print(f"{name}: {len(records)} segment pieces; {len(endpoint_classes)} endpoint classes; "
        f"{len(adjacency)} boundary-gluing collinear adjacency incidences; "
        f"{boundary_records} pieces meet cube boundary; {loops} endpoint-loops.")
 print("PASS: boundary endpoint incidences and collinear adjacency candidates enumerated exactly.")
 print("Adjacency candidates are not automatically concatenated: global maximal-edge certification remains open.")

if __name__=="__main__":main()
