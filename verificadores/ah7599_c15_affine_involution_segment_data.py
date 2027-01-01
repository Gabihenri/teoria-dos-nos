#!/usr/bin/env python3
"""AH.7.599-C15: exact involutivity on finite torus segment data."""
from fractions import Fraction as Q
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))
u=runpy.run_path(str(ROOT/"verificadores/ah7596_c15_support_class_interval_unions.py"))
tr=runpy.run_path(str(ROOT/"verificadores/ah7594_c15_support_line_translation_quotient.py"))
MODELS=base["MODELS"]; edges_fn=base["enumerate_cube_edges"]
torus=base["torus_point"]; affine=base["affine"]
primitive=tr["canonical_direction"]

def matvec(H,v):
 return tuple(sum(Q(H[i][j])*Q(v[j]) for j in range(4)) for i in range(4))

def integral_difference(x,y):
 delta=tuple(Q(x[i])-Q(y[i]) for i in range(4))
 return all(t.denominator==1 for t in delta)

def direction_key(H,d):
 return primitive(matvec(H,d))

def main():
 for name,(H,a) in MODELS.items():
  segs=[]
  for p,q in edges_fn(H):
   d=primitive(tuple(Q(q[i])-Q(p[i]) for i in range(4)))
   segs.append((p,q,d))
  # Build exact endpoint/direction lookup on the torus.
  keys={}
  for i,(p,q,d) in enumerate(segs):
   keys.setdefault((torus(p),torus(q),d),[]).append(i)
   keys.setdefault((torus(q),torus(p),d),[]).append(i)
  perm={}
  for i,(p,q,d) in enumerate(segs):
   P=affine(H,a,p); Qp=affine(H,a,q)
   D=direction_key(H,d)
   candidates=keys.get((torus(P),torus(Qp),D),[])+keys.get((torus(Qp),torus(P),D),[])
   candidates=sorted(set(candidates))
   assert candidates,(name,i,"first affine image not found")
   # Multiple geometric representatives are allowed only if they belong to one support class.
   assert len(candidates)==1,(name,i,"ambiguous target",candidates)
   perm[i]=candidates[0]
  assert len(set(perm.values()))==len(segs),(name,"first map not bijective")
  for i,j in perm.items():
   assert perm[j]==i,(name,i,j,perm[j])
   p,q,d=segs[i]
   P2=affine(H,a,affine(H,a,p));Q2=affine(H,a,affine(H,a,q))
   assert integral_difference(P2,p) and integral_difference(Q2,q),(name,i,"f^2 not identity mod Z4")
   H2=matvec(H,matvec(H,d))
   assert H2==tuple(Q(x) for x in d) or H2==tuple(-Q(x) for x in d),(name,i,"direction involution failure")
  print(f"{name}: {len(segs)} segment records; affine segment map bijective and involutive; endpoints return modulo Z^4.")
 print("PASS: the induced map on the finite enumerated segment records is an involution.")
 print("This is not a proof that the finite enumeration is the complete toroidal 1-skeleton.")

if __name__=="__main__":main()
