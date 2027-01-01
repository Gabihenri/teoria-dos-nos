#!/usr/bin/env python3
"""AH.7.586-C15: endpoint-edge incidence graph on the torus quotient."""
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
mod=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))
MODELS=mod["MODELS"]
enumerate_edges=mod["enumerate_cube_edges"]
edge_key=mod["edge_key"]
affine=mod["affine"]
torus_point=mod["torus_point"]

def endpoint_pair(edge):
 return edge[0],edge[1]

def main():
 for name,(H,a) in MODELS.items():
  cube_edges=enumerate_edges(H)
  quotient_edges={edge_key(p,q) for p,q in cube_edges}
  vertices={v for e in quotient_edges for v in endpoint_pair(e)}
  incidence=set()
  degree={v:0 for v in vertices}
  for e in quotient_edges:
   u,v=endpoint_pair(e)
   incidence.add((u,e,0)); incidence.add((v,e,1))
   degree[u]+=1; degree[v]+=1
  # Preserve two endpoint incidences for a loop even when u == v.
  assert len(incidence)==2*len(quotient_edges)
  assert all(d>0 for d in degree.values())
  image_edges=set()
  image_incidence=set()
  for e in quotient_edges:
   u,v,d=e
   U=affine(H,a,u)
   V=affine(H,a,tuple(u[i]+d[i] for i in range(4)))
   E=edge_key(U,V)
   image_edges.add(E)
   # Endpoint slots are unordered under canonical edge orientation, so test
   # incidence as a set of endpoint-class/edge pairs.
   image_incidence.add((torus_point(U),E))
   image_incidence.add((torus_point(V),E))
  source_incidence={(v,e) for v,e,_ in incidence}
  assert image_edges==quotient_edges,(name,"edge set not invariant")
  assert image_incidence==source_incidence,(name,"incidence relation not invariant")
  loops=sum(1 for e in quotient_edges if e[0]==e[1])
  print(f"{name}: {len(vertices)} endpoint classes; {len(quotient_edges)} "
        f"segment descriptors; {len(incidence)} endpoint incidences; {loops} loops.")
 print("PASS: endpoint-edge incidence relation is well-defined on enumerated descriptors and f-invariant.")
 print("This is the incidence graph of segment descriptors, not a proof of maximal torus edges.")
 print("No regular CW structure or higher-dimensional face poset is claimed.")

if __name__=="__main__":main()
