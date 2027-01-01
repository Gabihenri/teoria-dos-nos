#!/usr/bin/env python3
"""AH.7.592-C15: exact overlap audit for same-direction endpoint germs."""
from fractions import Fraction as Q
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))
align=runpy.run_path(str(ROOT/"verificadores/ah7590_c15_integer_translation_alignment.py"))
MODELS=base["MODELS"]; edges_fn=base["enumerate_cube_edges"]
torus=base["torus_point"]; affine=base["affine"]
primitive=align["primitive"]; integral_shift=align["integral_shift"]

def parameter_length(p,q,d):
 delta=tuple(q[i]-p[i] for i in range(4))
 den=sum(Q(x)*Q(x) for x in d)
 return sum(Q(delta[i])*Q(d[i]) for i in range(4))/den

def interval_relation(L,M):
 if L==M:return "equal"
 if L<M:return "first-contained"
 return "second-contained"

def main():
 for name,(H,a) in MODELS.items():
  germs={}
  for p,q in edges_fn(H):
   d=primitive(tuple(q[i]-p[i] for i in range(4)))
   L=parameter_length(p,q,d)
   assert L>0
   germs.setdefault(torus(p),[]).append((p,d,L))
   germs.setdefault(torus(q),[]).append((q,tuple(-x for x in d),L))
  pairs=0; overlaps=0; equal=0; contained=0; distinct_lengths=set()
  examples=[]
  for v,items in germs.items():
   for i,(p,d,L) in enumerate(items):
    for q,e,M in items[i+1:]:
     if e!=d:continue
     shift=integral_shift(p,q)
     assert shift is not None,(name,p,q)
     pairs+=1
     # After translating q to p, both germs occupy (0,L) and (0,M).
     overlaps+=1
     relation=interval_relation(L,M)
     if relation=="equal":equal+=1
     else:contained+=1
     distinct_lengths.add((min(L,M),max(L,M)))
     if len(examples)<5:examples.append((v,d,L,M,shift,relation))
  original={(v,d) for v,items in germs.items() for p,d,L in items}
  image=set()
  for v,items in germs.items():
   for p,d,L in items:
    P=affine(H,a,p)
    D=primitive(tuple(sum(H[i][j]*d[j] for j in range(4)) for i in range(4)))
    image.add((torus(P),D))
  assert image==original,(name,len(original),len(image))
  print(f"{name}: {len(germs)} endpoint classes; {pairs} same-direction pairs; "
        f"{overlaps} local overlap candidates; {equal} equal intervals; "
        f"{contained} strict containment pairs; {len(distinct_lengths)} length signatures.")
  for ex in examples:print("  sample:",ex)
 print("PASS: exact same-direction interval comparisons and affine invariance.")
 print("Same-direction germs share an initial one-sided interval after alignment; these are overlap candidates, not automatically duplicate edges.")
 print("Global segment identity, line coincidence, and maximal-edge decomposition remain unresolved.")

if __name__=="__main__":main()
