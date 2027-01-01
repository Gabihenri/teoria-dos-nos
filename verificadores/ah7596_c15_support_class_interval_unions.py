#!/usr/bin/env python3
"""AH.7.596-C15: exact interval unions within translated support classes."""
from fractions import Fraction as Q
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
eq=runpy.run_path(str(ROOT/"verificadores/ah7595_c15_support_equivalence_axioms.py"))
base=runpy.run_path(str(ROOT/"verificadores/ah7594_c15_support_line_translation_quotient.py"))
MODELS=eq["MODELS"]; edges_fn=eq["edges_fn"]
canonical_direction=eq["canonical_direction"]; align=eq["align"]
dot=base["dot"]

def interval(p,q,d):
 dd=dot(d,d)
 return tuple(sorted((dot(p,d)/dd,dot(q,d)/dd)))

def translate_interval(I,z,d):
 shift=dot(z,d)/dot(d,d)
 return I[0]+shift,I[1]+shift

def merge_intervals(intervals):
 if not intervals:return [],[]
 ordered=sorted(intervals)
 merged=[list(ordered[0])]
 gaps=[]
 for lo,hi in ordered[1:]:
  prev=merged[-1]
  if lo<=prev[1]:
   prev[1]=max(prev[1],hi)
  else:
   gaps.append((prev[1],lo))
   merged.append([lo,hi])
 return [tuple(x) for x in merged],gaps

def main():
 for name,(H,a) in MODELS.items():
  segments=[]
  for p,q in edges_fn(H):
   d=canonical_direction(tuple(q[i]-p[i] for i in range(4)))
   segments.append((p,q,d,interval(p,q,d)))
  groups=[]
  for seg in segments:
   p,q,d,I=seg
   target=None
   for group in groups:
    rp,rq,rd,rI=group[0]
    if d==rd and align(rp,p,d) is not None:
     target=group;break
   if target is None:groups.append([seg])
   else:target.append(seg)
  total_components=0;total_gaps=0;largest=0;class_sizes=[]
  for group in groups:
   rp,rq,rd,rI=group[0]
   lifted=[]
   for p,q,d,I in group:
    found=align(rp,p,d)
    assert found is not None
    z,t=found
    lifted.append(translate_interval(I,z,d))
   merged,gaps=merge_intervals(lifted)
   total_components+=len(merged);total_gaps+=len(gaps)
   largest=max(largest,len(group));class_sizes.append(len(group))
   # Every input interval must be contained in exactly one merged component.
   for lo,hi in lifted:
    assert sum(1 for a,b in merged if a<=lo and hi<=b)==1
  print(f"{name}: {len(segments)} segments; {len(groups)} support classes; "
        f"class sizes {sorted(class_sizes)}; {total_components} interval-union components; "
        f"{total_gaps} gaps between components; largest class {largest}.")
 print("PASS: exact rational interval unions computed in one representative lift per translated support class.")
 print("Components and gaps describe the finite enumerated segment family; no global torus edge completeness is claimed.")

if __name__=="__main__":main()
