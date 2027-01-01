#!/usr/bin/env python3
"""AH.7.591-C15: exact interval audit for aligned opposite endpoint germs."""
from fractions import Fraction as Q
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))
align=runpy.run_path(str(ROOT/"verificadores/ah7590_c15_integer_translation_alignment.py"))
MODELS=base["MODELS"]; edges_fn=base["enumerate_cube_edges"]
torus=base["torus_point"]; affine=base["affine"]
primitive=align["primitive"]; integral_shift=align["integral_shift"]

def length_parameter(delta,d):
 den=sum(Q(x)*Q(x) for x in d)
 return sum(Q(delta[i])*Q(d[i]) for i in range(4))/den

def main():
 for name,(H,a) in MODELS.items():
  germs={}
  for p,q in edges_fn(H):
   d=primitive(tuple(q[i]-p[i] for i in range(4)))
   ell=length_parameter(tuple(q[i]-p[i] for i in range(4)),d)
   assert ell>0
   germs.setdefault(torus(p),[]).append((p,d,ell))
   germs.setdefault(torus(q),[]).append((q,tuple(-x for x in d),ell))
  opposite=0; same_direction=0; max_left=max_right=Q(0)
  canonical=set()
  for v,items in germs.items():
   for i,(p,d,L) in enumerate(items):
    for q,e,M in items[i+1:]:
     shift=integral_shift(p,q)
     assert shift is not None,(name,p,q)
     if e==tuple(-x for x in d):
      opposite+=1
      # Translate the second endpoint to p. The two open intervals are
      # (-M,0) and (0,L) in the common primitive coordinate.
      assert L>0 and M>0
      max_left=max(max_left,M);max_right=max(max_right,L)
      canonical.add((v,d,min(L,M),max(L,M)))
     elif e==d:
      same_direction+=1
      # Same-side germs may overlap; record, do not merge.
  # Invariance of endpoint classes and tangent directions under f.
  original={(v,d) for v,items in germs.items() for p,d,L in items}
  image=set()
  for v,items in germs.items():
   for p,d,L in items:
    P=affine(H,a,p)
    D=primitive(tuple(sum(H[i][j]*d[j] for j in range(4)) for i in range(4)))
    image.add((torus(P),D))
  assert image==original,(name,len(original),len(image))
  print(f"{name}: {len(germs)} endpoint classes; {opposite} opposite-germ pairs; "
        f"{same_direction} same-direction pairs; {len(canonical)} distinct interval-pair signatures; "
        f"max observed outward parameters {max_left}, {max_right}.")
 print("PASS: every tested opposite pair yields two positive rational one-sided intervals meeting at the aligned basepoint.")
 print("The open intervals lie on opposite sides and hence do not overlap locally; same-direction pairs remain overlap candidates.")
 print("This does not prove global maximality, face-gluing completeness, or a CW decomposition.")

if __name__=="__main__":main()
