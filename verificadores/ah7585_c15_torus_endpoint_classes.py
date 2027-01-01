#!/usr/bin/env python3
"""AH.7.585-C15: exact endpoint classes under torus boundary gluing."""
from fractions import Fraction as Q
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
edges_mod=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))
verts_mod=runpy.run_path(str(ROOT/"verificadores/ah7581_c15_arrangement_vertices.py"))
MODELS=edges_mod["MODELS"]
enumerate_edges=edges_mod["enumerate_cube_edges"]
affine=edges_mod["affine"]
vertices_fn=verts_mod["arrangement_vertices"]

def mod1(x):
 return x-(x.numerator//x.denominator)

def torus(p):
 return tuple(mod1(x) for x in p)

def main():
 for name,(H,a) in MODELS.items():
  edges=enumerate_edges(H)
  endpoints={p for e in edges for p in e}
  classes={torus(p) for p in endpoints}
  # Every exact arrangement vertex must occur among segment endpoints.
  vertices,_=vertices_fn(H)
  missing={torus(v) for v in vertices}-classes
  assert not missing,(name,"arrangement vertices absent from endpoint set",len(missing))
  # Affine map on quotient endpoint classes.
  image={torus(affine(H,a,p)) for p in endpoints}
  assert image==classes,(name,"endpoint classes not invariant",len(image),len(classes))
  # Verify f^2=id on every endpoint modulo Z^4.
  for p in endpoints:
   fp=affine(H,a,p)
   ffp=affine(H,a,fp)
   assert torus(ffp)==torus(p),(name,"f^2 is not identity on endpoint",p)
  boundary={p for p in endpoints if any(x in (0,1) for x in p)}
  boundary_classes={torus(p) for p in boundary}
  print(f"{name}: {len(edges)} cube segments; {len(endpoints)} cube endpoints; "
        f"{len(classes)} torus endpoint classes; {len(boundary_classes)} classes meet cube boundary.")
 print("PASS: exact endpoint quotient is complete on enumerated segments and f-invariant.")
 print("This glues endpoint classes only; it does not merge collinear segments across boundary.")
 print("No torus edge count, full face poset, or chain complex is claimed.")

if __name__=="__main__":main()
