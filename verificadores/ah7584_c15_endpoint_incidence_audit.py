#!/usr/bin/env python3
"""AH.7.584-C15: audit endpoint strata and cube-boundary cuts."""
from fractions import Fraction as Q
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
edge_mod=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))
vert_mod=runpy.run_path(str(ROOT/"verificadores/ah7581_c15_arrangement_vertices.py"))
MODELS=edge_mod["MODELS"]
enumerate_edges=edge_mod["enumerate_cube_edges"]
edge_key=edge_mod["edge_key"]
affine=edge_mod["affine"]
vertices_fn=vert_mod["arrangement_vertices"]

def on_boundary(p):
 return any(v==0 or v==1 for v in p)

def main():
 for name,(H,a) in MODELS.items():
  edges=enumerate_edges(H)
  vertices,_=vertices_fn(H)
  endpoints={p for e in edges for p in e}
  genuine={p for p in endpoints if p in vertices}
  boundary={p for p in endpoints if on_boundary(p)}
  unexplained=endpoints-genuine-boundary
  assert not unexplained,(name,len(unexplained),next(iter(unexplained)))
  # Boundary cuts are bookkeeping artifacts of the chosen cube; they must
  # be distinguished from actual arrangement vertices before torus gluing.
  assert genuine <= endpoints
  # Test that affine images of genuine arrangement vertices remain genuine.
  image_vertices={tuple((sum(H[i][j]*p[j] for j in range(4))+Q(a[i],2)) %
                        1 for i in range(4)) for p in genuine}
  assert image_vertices==genuine,(name,len(image_vertices),len(genuine))
  print(f"{name}: {len(edges)} cube segments; {len(endpoints)} distinct endpoints; "
        f"{len(genuine)} arrangement vertices; {len(boundary-genuine)} boundary-only cuts.")
 print("PASS: every segment endpoint is either an arrangement vertex or a cube-boundary cut.")
 print("Boundary-only cuts must be glued, not promoted to torus 0-cells.")
 print("This is an endpoint audit, not a complete incidence or face-poset proof.")

if __name__=="__main__":main()
