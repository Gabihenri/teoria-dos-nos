#!/usr/bin/env python3
"""AH.7.590-C15: exact integer-translation alignment of opposite endpoint germs."""
from fractions import Fraction as Q
from math import gcd, lcm
from functools import reduce
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))
MODELS=base["MODELS"]; edges_fn=base["enumerate_cube_edges"]
torus=base["torus_point"]; affine=base["affine"]

def primitive(v):
 den=1
 for x in v: den=lcm(den,x.denominator)
 z=[int(x*den) for x in v]
 g=reduce(gcd,(abs(x) for x in z if x),0)
 if not g: raise ValueError("zero direction")
 return tuple(x//g for x in z)

def neg(v):return tuple(-x for x in v)

def integral_shift(p,q):
 delta=tuple(q[i]-p[i] for i in range(4))
 if any(x.denominator!=1 for x in delta):return None
 return tuple(int(x) for x in delta)

def main():
 for name,(H,a) in MODELS.items():
  germs={}
  for p,q in edges_fn(H):
   d=primitive(tuple(q[i]-p[i] for i in range(4)))
   germs.setdefault(torus(p),[]).append((p,d))
   germs.setdefault(torus(q),[]).append((q,neg(d)))
  candidates=set(); checked=0
  for v,items in germs.items():
   for i in range(len(items)):
    p,d=items[i]
    for j in range(i+1,len(items)):
     q,e=items[j]
     if e!=neg(d):continue
     shift=integral_shift(p,q)
     assert shift is not None,(name,p,q)
     # Canonical record independent of which germ is listed first.
     record=(v,min(d,e),max(shift,tuple(-x for x in shift)))
     candidates.add(record);checked+=1
  # Apply the affine map to each endpoint germ, retaining its lifted endpoint.
  image=set()
  for v,items in germs.items():
   for p,d in items:
    P=affine(H,a,p)
    D=primitive(tuple(sum(H[i][j]*d[j] for j in range(4)) for i in range(4)))
    image.add((torus(P),tuple(P),D))
  original={(v,tuple(p),d) for v,items in germs.items() for p,d in items}
  assert image==original,(name,len(original),len(image))
  print(f"{name}: {sum(map(len,germs.values()))} lifted endpoint germs; "
        f"{len(germs)} torus endpoint classes; {len(candidates)} opposite-germ translation candidates.")
 print("PASS: opposite germs at equal torus endpoints differ by exact integer translations; germ set affine invariant.")
 print("Candidates are local concatenation data only; maximality, overlap, and boundary-face identifications are not certified.")

if __name__=="__main__":main()
