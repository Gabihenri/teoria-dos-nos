#!/usr/bin/env python3
"""AH.7.587-C15: exact tangent-germ continuation at torus endpoint classes."""
from fractions import Fraction as Q
from math import gcd, lcm
from functools import reduce
import runpy

ROOT=__import__("pathlib").Path(__file__).resolve().parents[1]
mod=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))
MODELS=mod["MODELS"]; enumerate_edges=mod["enumerate_cube_edges"]
affine=mod["affine"]; torus=mod["torus_point"]

def primitive(v):
 den=1
 for x in v: den=lcm(den,x.denominator)
 z=[int(x*den) for x in v]
 g=reduce(gcd,(abs(x) for x in z if x),0)
 if not g: raise ValueError("zero tangent")
 return tuple(x//g for x in z)

def neg(v):return tuple(-x for x in v)

def main():
 for name,(H,a) in MODELS.items():
  edges=enumerate_edges(H)
  germs=set()
  for p,q in edges:
   d=tuple(q[i]-p[i] for i in range(4))
   germs.add((torus(p),primitive(d)))
   germs.add((torus(q),primitive(neg(d))))
  by_vertex={}
  for v,d in germs:by_vertex.setdefault(v,set()).add(d)
  continuations=set();branch_vertices=0
  for v,ds in by_vertex.items():
   for d in ds:
    if neg(d) in ds:
     continuations.add((v,min(d,neg(d))))
   if len(ds)>2:branch_vertices+=1
  # Exact affine action on tangent germs: linear part H maps tangent vectors.
  image=set()
  for v,d in germs:
   fv=torus(affine(H,a,v))
   fd=primitive(tuple(sum(H[i][j]*d[j] for j in range(4)) for i in range(4)))
   image.add((fv,fd))
  assert image==germs,(name,len(germs),len(image),len(image-germs),len(germs-image))
  print(f"{name}: {len(by_vertex)} endpoint classes; {len(germs)} distinct tangent germs; "
        f"{len(continuations)} opposite-direction continuation pairs; {branch_vertices} classes with >2 germs.")
 print("PASS: exact tangent-germ sets are invariant under the affine involution.")
 print("Opposite germs are continuation candidates, not automatically concatenated edges.")
 print("Arrangement vertices and higher-dimensional incidences still require separate analysis.")

if __name__=="__main__":main()
