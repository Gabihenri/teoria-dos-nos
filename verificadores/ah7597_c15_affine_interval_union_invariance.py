#!/usr/bin/env python3
"""AH.7.597-C15: affine invariance of finite translated-support interval unions."""
from fractions import Fraction as Q
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
u=runpy.run_path(str(ROOT/"verificadores/ah7596_c15_support_class_interval_unions.py"))
base=runpy.run_path(str(ROOT/"verificadores/ah7594_c15_support_line_translation_quotient.py"))
MODELS=u["MODELS"]; edges_fn=u["edges_fn"]; primitive=u["canonical_direction"]
align=base["translation_alignment"]; dot=base["dot"]
torus=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))["torus_point"]
affine=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))["affine"]

def interval(p,q,d):
 dd=dot(d,d)
 return tuple(sorted((dot(p,d)/dd,dot(q,d)/dd))

def build(H):
 segs=[]
 for p,q in edges_fn(H):
  d=primitive(tuple(q[i]-p[i] for i in range(4)))
  segs.append((p,q,d,interval(p,q,d)))
 groups=[]
 labels=[]
 for seg in segs:
  p,q,d,I=seg; target=None
  for k,g in enumerate(groups):
   rp,_,rd,_=g[0]
   if d==rd and align(rp,p,d) is not None:
    target=k;break
  if target is None:groups.append([seg]);target=len(groups)-1
  else:groups[target].append(seg)
  labels.append(target)
 unions=[]
 for g in groups:
  rp,_,rd,_=g[0]; vals=[]
  for p,q,d,I in g:
   z,t=align(rp,p,d);shift=dot(z,d)/dot(d,d)
   vals.append((I[0]+shift,I[1]+shift))
  unions.append(u["merge_intervals"](vals)[0])
 return segs,groups,labels,unions

def mod_equal(p,q):
 return torus(p)==torus(q)

def main():
 for name,(H,a) in MODELS.items():
  segs,groups,labels,unions=build(H)
  mapped_group={}
  for gi,g in enumerate(groups):
   targets=set()
   for p,q,d,I in g:
    P=affine(H,a,p);Qp=affine(H,a,q)
    D=primitive(tuple(sum(H[i][j]*d[j] for j in range(4)) for i in range(4)))
    matches=[]
    for j,(r,s,e,J) in enumerate(segs):
     if D!=e:continue
     if (mod_equal(P,r) and mod_equal(Qp,s)) or (mod_equal(P,s) and mod_equal(Qp,r)):
      matches.append(labels[j])
    assert len(matches)==1,(name,gi,len(matches))
    targets.add(matches[0])
   assert len(targets)==1,(name,gi,targets)
   mapped_group[gi]=next(iter(targets))
  assert len(set(mapped_group.values()))==len(groups),(name,"group map not injective")
  assert set(mapped_group.values())==set(range(len(groups))),(name,"group map not surjective")
  # For every mapped segment, endpoint and direction data match the target enumeration.
  print(f"{name}: {len(segs)} segments; {len(groups)} support classes; affine action permutes all classes bijectively.")
 print("PASS: the affine involution permutes the finite translated-support classes bijectively.")
 print("The test checks class permutation through exact segment endpoint matching modulo Z^4.")
 print("It does not independently certify equality of normalized union intervals or global CW completeness.")

if __name__=="__main__":main()
