#!/usr/bin/env python3
"""AH.7.604-C15: exact orientation-reversal and lift-normalization identities."""
from fractions import Fraction as Q
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
eq=runpy.run_path(str(ROOT/"verificadores/ah7595_c15_support_equivalence_axioms.py"))
base=runpy.run_path(str(ROOT/"verificadores/ah7594_c15_support_line_translation_quotient.py"))
unions=runpy.run_path(str(ROOT/"verificadores/ah7596_c15_support_class_interval_unions.py"))
MODELS=eq["MODELS"]; edges_fn=eq["edges_fn"]
primitive=eq["canonical_direction"]; equivalent=eq["support_equivalent"]
align=base["translation_alignment"]; dot=base["dot"]
merge=unions["merge_intervals"]

def coord(p,d):
 return dot(p,d)/dot(d,d)

def norm_union(group,anchor_index,translation,direction_sign=1):
 ap,aq,d,_=group[anchor_index]
 d=tuple(direction_sign*x for x in d)
 anchor=tuple(ap[i]+translation[i] for i in range(4))
 origin=coord(anchor,d)
 values=[]
 for p,q,_,I in group:
  found=align(anchor,p,d)
  assert found is not None,("alignment failed",anchor,p,d)
  z,_=found
  shift=dot(z,d)/dot(d,d)
  lo,hi=I
  if direction_sign==-1:
   lo,hi=-hi,-lo
  values.append((lo+shift-origin,hi+shift-origin))
 return merge(values)[0]

def reflect_union(U):
 return sorted([(-hi,-lo) for lo,hi in U])

def segments_for(H):
 out=[]
 for p,q in edges_fn(H):
  d=primitive(tuple(q[i]-p[i] for i in range(4)))
  out.append((p,q,d,unions["interval"](p,q,d)))
 return out

def integer_shifts():
 vals={(0,0,0,0)}
 for i in range(4):
  for n in (-5,-2,-1,1,2,5):
   v=[0]*4;v[i]=n;vals.add(tuple(v))
 vals.update([(1,2,3,4),(-7,11,-13,17),(29,-31,37,-41)])
 return sorted(vals)

def main():
 shifts=integer_shifts()
 for name,(H,a) in MODELS.items():
  segs=segments_for(H);remaining=set(range(len(segs)));classes=[]
  while remaining:
   i=min(remaining)
   ids=[j for j in sorted(remaining) if equivalent(segs[i],segs[j])]
   assert ids
   classes.append([segs[j] for j in ids]);remaining.difference_update(ids)
  checks=0
  for ci,g in enumerate(classes):
   baseline=norm_union(g,0,(0,0,0,0),1)
   for anchor in range(len(g)):
    forward=norm_union(g,anchor,(0,0,0,0),1)
    reverse=norm_union(g,anchor,(0,0,0,0),-1)
    assert forward==baseline,(name,ci,anchor,"anchor normalization")
    assert reverse==reflect_union(forward),(name,ci,anchor,"orientation reversal")
    for w in shifts:
     translated=norm_union(g,anchor,w,1)
     assert translated==forward,(name,ci,anchor,w,"lift translation")
     checks+=1
  print(f"{name}: {len(classes)} classes; {checks} lift-translation checks; anchor and orientation identities PASS.")
 print("PASS: exact rational normalization is invariant under integer lift changes and transforms by t -> -t under direction reversal.")
 print("Scope: finite AH.583 segment family and implemented support relation; no global toroidal 1-skeleton completeness claim.")

if __name__=="__main__":main()
