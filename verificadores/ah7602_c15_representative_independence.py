#!/usr/bin/env python3
"""AH.7.602-C15: independence from the chosen translated-support representative."""
from fractions import Fraction as Q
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

def normalized_union(group,anchor_index):
 ap,aq,ad,_=group[anchor_index]
 values=[]
 for p,q,d,I in group:
  assert d==ad
  found=align(ap,p,ad)
  assert found is not None
  z,t=found
  shift=dot(z,ad)/dot(ad,ad)
  origin=coord(ap,ad)
  values.append((I[0]+shift-origin,I[1]+shift-origin))
 return merge(values)[0]

def build_segments(H):
 out=[]
 for p,q in edges_fn(H):
  d=canonical_direction(tuple(q[i]-p[i] for i in range(4)))
  out.append((p,q,d,unions["interval"](p,q,d)))
 return out

def main():
 for name,(H,a) in MODELS.items():
  segments=build_segments(H)
  remaining=set(range(len(segments)))
  classes=[]
  while remaining:
   i=min(remaining); anchor=segments[i]
   group_indices=[j for j in sorted(remaining) if equivalent(anchor,segments[j])]
   assert group_indices and i in group_indices
   classes.append([segments[j] for j in group_indices])
   remaining.difference_update(group_indices)
  total_representative_checks=0
  for ci,group in enumerate(classes):
   baseline=normalized_union(group,0)
   for k in range(len(group)):
    candidate=normalized_union(group,k)
    assert candidate==baseline,(name,ci,k,baseline,candidate)
    total_representative_checks+=1
   # Also check that all members are mutually equivalent, preventing greedy class leakage.
   for i in range(len(group)):
    for j in range(i+1,len(group)):
     assert equivalent(group[i],group[j]),(name,ci,i,j,"non-equivalent members")
  print(f"{name}: {len(segments)} segments; {len(classes)} support classes; "
        f"{total_representative_checks} representative-normalization checks; all unions invariant.")
 print("PASS: normalized rational interval unions are independent of every member chosen as class representative.")
 print("Scope: finite AH.583 segment set and the implemented translated-support relation; not global torus-edge completeness.")

if __name__=="__main__":main()
