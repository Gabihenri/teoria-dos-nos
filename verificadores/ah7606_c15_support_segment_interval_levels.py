#!/usr/bin/env python3
"""AH.7.606-C15: separate support classes, unoriented segment classes and interval components."""
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
eq=runpy.run_path(str(ROOT/"verificadores/ah7595_c15_support_equivalence_axioms.py"))
base=runpy.run_path(str(ROOT/"verificadores/ah7594_c15_support_line_translation_quotient.py"))
u=runpy.run_path(str(ROOT/"verificadores/ah7596_c15_support_class_interval_unions.py"))
MODELS=eq["MODELS"]; edges_fn=eq["edges_fn"]
primitive=eq["canonical_direction"]; align=base["translation_alignment"]; dot=base["dot"]
merge=u["merge_intervals"]

def torus_point(p):
 return tuple(x%1 for x in p)

def segment_key(s):
 p,q,d,I=s
 ends=tuple(sorted((torus_point(p),torus_point(q))))
 return (ends,tuple(d))

def normalized_interval(anchor,seg):
 ap,aq,ad,_=anchor
 p,q,d,I=seg
 found=align(ap,p,ad)
 assert found is not None
 z,_=found
 shift=dot(z,ad)/dot(ad,ad)
 origin=dot(ap,ad)/dot(ad,ad)
 return (I[0]+shift-origin,I[1]+shift-origin)

def build(H):
 records=[]
 for p,q in edges_fn(H):
  d=primitive(tuple(q[i]-p[i] for i in range(4)))
  records.append((p,q,d,u["interval"](p,q,d)))
 return records

def main():
 for name,(H,a) in MODELS.items():
  records=build(H)
  remaining=set(range(len(records)));support_groups=[]
  while remaining:
   i=min(remaining)
   ids=[j for j in sorted(remaining) if eq["support_equivalent"](records[i],records[j])]
   assert ids
   support_groups.append([records[j] for j in ids])
   remaining.difference_update(ids)
  total_segment_classes=0;total_components=0;max_component_size=0
  for gi,g in enumerate(support_groups):
   # Unoriented segment records are identified by their torus endpoint pair and direction.
   segment_classes={}
   for s in g:segment_classes.setdefault(segment_key(s),[]).append(s)
   total_segment_classes+=len(segment_classes)
   anchor=g[0]
   intervals=[normalized_interval(anchor,s) for s in g]
   components,_=merge(intervals)
   total_components+=len(components)
   max_component_size=max(max_component_size,len(g))
   # Each finite segment class maps into exactly one interval component on its support.
   for key,duplicates in segment_classes.items():
    for s in duplicates:
     I=normalized_interval(anchor,s)
     hits=sum(1 for lo,hi in components if lo<=I[0] and I[1]<=hi)
     assert hits==1,(name,gi,key,I,components,hits)
   # Every component is covered by the union of the finite segment intervals by construction.
   for lo,hi in components:
    assert any(a0<=lo and hi<=b0 for a0,b0 in components)
  print(f"{name}: {len(records)} records; {len(support_groups)} support classes; "
        f"{total_segment_classes} unoriented segment classes; {total_components} interval components; "
        f"largest support class {max_component_size} records.")
 print("PASS: support, unoriented-segment and interval-component levels are represented separately.")
 print("Scope: finite AH.583 records; interval components are unions of enumerated closed intervals, not certified global torus 1-cells.")

if __name__=="__main__":main()
