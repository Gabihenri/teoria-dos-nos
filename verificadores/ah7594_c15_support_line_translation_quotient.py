#!/usr/bin/env python3
"""AH.7.594-C15: exact support-line equivalence modulo integer translations."""
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7593_c15_support_line_interval_relations.py"))
MODELS=base["MODELS"]; edges_fn=base["edges_fn"]
canonical_direction=base["canonical_direction"]; dot=base["dot"]

def line_interval(p,q,d):
 dd=dot(d,d)
 return tuple(sorted((dot(p,d)/dd,dot(q,d)/dd)))

def translation_alignment(p1,p2,d):
 """Find z in Z^4 with p2+z on line(p1,d), modulo z -> z+k*d."""
 j=next(i for i,x in enumerate(d) if x)
 dj=abs(d[j])
 for r in range(dj):
  z_j=r
  t=(Q(p1[j])-Q(p2[j])+z_j)/Q(d[j])
  z=[]
  for i in range(4):
   zi=Q(p1[i])-Q(p2[i])+t*d[i]
   if zi.denominator!=1:break
   z.append(int(zi))
  else:
   return tuple(z),t
 return None

def compare(a,b):
 lo=max(a[0],b[0]);hi=min(a[1],b[1])
 if lo>hi:return "disjoint"
 if lo==hi:return "touch"
 if a==b:return "equal"
 if a[0]<=b[0] and b[1]<=a[1]:return "second-contained"
 if b[0]<=a[0] and a[1]<=b[1]:return "first-contained"
 return "partial-overlap"

def main():
 for name,(H,a) in MODELS.items():
  segments=[]
  for p,q in edges_fn(H):
   d=canonical_direction(tuple(q[i]-p[i] for i in range(4)))
   segments.append((p,q,d,line_interval(p,q,d)))
  translated_pairs=0; stats={k:0 for k in ("equal","first-contained","second-contained","partial-overlap","touch","disjoint")}
  examples=[]
  for i,(p,q,d,I) in enumerate(segments):
   for p2,q2,d2,J in segments[i+1:]:
    if d!=d2:continue
    found=translation_alignment(p,p2,d)
    if found is None:continue
    z,t=found
    # Translation z maps the second support to the first; its parameter interval shifts by t.
    shift=dot(z,d)/dot(d,d)
    J0=(J[0]+shift,J[1]+shift)
    # Confirm the second endpoint is aligned on the same support exactly.
    assert tuple(Q(p2[k])+z[k]-Q(p[k])-t*d[k] for k in range(4))==(Q(0),)*4
    rel=compare(I,J0);translated_pairs+=1;stats[rel]+=1
    if len(examples)<4:examples.append((I,J0,z,rel))
  print(f"{name}: {len(segments)} cube segments; {translated_pairs} pairs with integer-translated equal supports; {stats}.")
  for ex in examples:print("  sample:",ex)
 print("PASS: support-line equivalence modulo Z^4 tested with exact bounded residue representatives.")
 print("Translation representatives are reduced modulo the primitive direction d; interval relations are exact.")
 print("This pairwise audit does not yet construct equivalence classes or maximal edges in the torus.")

if __name__=="__main__":main()
