#!/usr/bin/env python3
"""AH.7.603-C15: invariance under arbitrary tested integer lift translations."""
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
eq=runpy.run_path(str(ROOT/"verificadores/ah7595_c15_support_equivalence_axioms.py"))
base=runpy.run_path(str(ROOT/"verificadores/ah7594_c15_support_line_translation_quotient.py"))
unions=runpy.run_path(str(ROOT/"verificadores/ah7596_c15_support_class_interval_unions.py"))
MODELS=eq["MODELS"]; edges_fn=eq["edges_fn"]
canonical_direction=eq["canonical_direction"]; equivalent=eq["support_equivalent"]
align=base["translation_alignment"]; dot=base["dot"]
merge=unions["merge_intervals"]

def coord(p,d):
 return dot(p,d)/dot(d,d)

def normalized_union(group,anchor_index,translation):
 ap,aq,ad,_=group[anchor_index]
 shifted_anchor=tuple(ap[i]+translation[i] for i in range(4))
 values=[]
 for p,q,d,I in group:
  assert d==ad
  found=align(shifted_anchor,p,d)
  assert found is not None,("no alignment",translation,p)
  z,t=found
  shift=dot(z,d)/dot(d,d)
  origin=coord(shifted_anchor,d)
  values.append((I[0]+shift-origin,I[1]+shift-origin))
 return merge(values)[0]

def build_segments(H):
 out=[]
 for p,q in edges_fn(H):
  d=canonical_direction(tuple(q[i]-p[i] for i in range(4)))
  out.append((p,q,d,unions["interval"](p,q,d)))
 return out

def translation_vectors():
 vectors={(0,0,0,0)}
 for i in range(4):
  for c in (-7,-3,-1,1,3,7):
   v=[0]*4;v[i]=c;vectors.add(tuple(v))
 for v in [(1,1,1,1),(-1,2,-3,5),(13,-8,21,-34),(101,0,-37,9),(-11,-17,4,29)]:
  vectors.add(v)
 return sorted(vectors)

def main():
 shifts=translation_vectors()
 for name,(H,a) in MODELS.items():
  segments=build_segments(H);remaining=set(range(len(segments)));classes=[]
  while remaining:
   i=min(remaining);group_idx=[j for j in sorted(remaining) if equivalent(segments[i],segments[j])]
   assert group_idx
   classes.append([segments[j] for j in group_idx]);remaining.difference_update(group_idx)
  checks=0
  for ci,g in enumerate(classes):
   baseline=normalized_union(g,0,(0,0,0,0))
   for anchor in range(len(g)):
    for w in shifts:
     candidate=normalized_union(g,anchor,w)
     assert candidate==baseline,(name,ci,anchor,w,baseline,candidate)
     checks+=1
  print(f"{name}: {len(classes)} classes; {len(shifts)} integer shifts per anchor; {checks} exact comparisons passed.")
 print("PASS: normalized interval unions are invariant under all tested integer changes of lift and all class anchors.")
 print("The test is finite; the algebraic cancellation is documented, but this is not a proof of global torus-edge completeness.")

if __name__=="__main__":main()
