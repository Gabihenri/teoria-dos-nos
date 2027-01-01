#!/usr/bin/env python3
"""AH.7.598-C15: exact affine transport of normalized support interval unions."""
from fractions import Fraction as Q
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
u=runpy.run_path(str(ROOT/"verificadores/ah7596_c15_support_class_interval_unions.py"))
base=runpy.run_path(str(ROOT/"verificadores/ah7594_c15_support_line_translation_quotient.py"))
torusmod=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))
MODELS=u["MODELS"]; edges_fn=u["edges_fn"]; primitive=u["canonical_direction"]
align=base["translation_alignment"]; dot=base["dot"]
affine=torusmod["affine"]; torus=torusmod["torus_point"]

def coord(p,d):
 return dot(p,d)/dot(d,d)

def build(H):
 segs=[]
 for p,q in edges_fn(H):
  d=primitive(tuple(q[i]-p[i] for i in range(4)))
  segs.append((p,q,d,tuple(sorted((coord(p,d),coord(q,d))))))
 groups=[];labels=[]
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
   z,t=align(rp,p,d)
   vals.append((coord(tuple(p[i]+z[i] for i in range(4)),d),
                coord(tuple(q[i]+z[i] for i in range(4)),d)))
  unions.append(u["merge_intervals"](vals)[0])
 return segs,groups,labels,unions

def scalar_multiple(v,d):
 j=next(i for i,x in enumerate(d) if x)
 c=Q(v[j],d[j])
 assert tuple(c*x for x in d)==tuple(Q(x) for x in v)
 return c

def main():
 for name,(H,a) in MODELS.items():
  segs,groups,labels,unions=build(H)
  class_map={}
  transformed=[]
  for gi,g in enumerate(groups):
   targets=set()
   for p,q,d,I in g:
    P=affine(H,a,p); Qp=affine(H,a,q)
    Hd=tuple(sum(H[i][j]*d[j] for j in range(4)) for i in range(4))
    D=primitive(Hd); c=scalar_multiple(Hd,D)
    matches=[]
    for j,(r,s,e,J) in enumerate(segs):
     if e!=D:continue
     if (torus(P)==torus(r) and torus(Qp)==torus(s)) or (torus(P)==torus(s) and torus(Qp)==torus(r)):
      matches.append(labels[j])
    assert matches,(name,gi,"missing target segment")
    targets.update(matches)
   assert len(targets)==1,(name,gi,targets)
   class_map[gi]=next(iter(targets))
   source_rep=groups[gi][0][0]
   target_rep=groups[class_map[gi]][0][0]
   rp,rq,rd,_=groups[class_map[gi]][0]
   mapped_intervals=[]
   for p,q,d,I in g:
    P=affine(H,a,p); Qp=affine(H,a,q)
    # Find an integer translate of P on the target representative support.
    found=align(rp,P,D)
    assert found is not None,(name,gi,"translated support alignment failed")
    z,t=found
    # Parameter of P+z in target representative coordinates.
    base_coord=coord(tuple(P[i]+z[i] for i in range(4)),D)
    c=scalar_multiple(tuple(sum(H[i][j]*d[j] for j in range(4)) for i in range(4)),D)
    source_coords=(coord(p,d),coord(q,d))
    mapped=tuple(sorted((base_coord+c*(x-source_coords[0]) for x in source_coords)))
    # Recompute from both transformed endpoints to catch orientation/translation errors.
    Qaligned=tuple(Qp[i]+z[i] for i in range(4))
    expected_q=tuple(Q(rp[i])+ (base_coord-coord(rp,D)+c*(source_coords[1]-source_coords[0]))*D[i] for i in range(4))
    assert Qaligned==expected_q,(name,gi,"second endpoint parameter mismatch")
    mapped_intervals.append(mapped)
   mapped_union=u["merge_intervals"](mapped_intervals)[0]
   target_union=unions[class_map[gi]]
   assert mapped_union==target_union,(name,gi,class_map[gi],mapped_union,target_union)
   transformed.append((gi,class_map[gi]))
  assert len(set(class_map.values()))==len(groups)
  assert set(class_map.values())==set(range(len(groups)))
  print(f"{name}: {len(groups)} support classes; affine class permutation bijective; all normalized interval unions agree exactly.")
 print("PASS: exact rational affine transport preserves normalized interval unions.")
 print("Scope: finite AH.583 segment enumeration and its translated-support classes; no global CW completeness claim.")

if __name__=="__main__":main()
