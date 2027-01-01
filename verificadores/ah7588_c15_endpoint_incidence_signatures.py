#!/usr/bin/env python3
"""AH.7.588-C15: exact hyperplane-family signatures at torus endpoint classes."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
m=runpy.run_path(str(ROOT/"verificadores/ah7587_c15_tangent_germ_continuation.py"))
base=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))
MODELS=m["MODELS"]; edges_fn=base["enumerate_cube_edges"]; torus=base["torus_point"]
rank=base["rref_rank"]

def families(H):
 ns=[tuple(int(i==j) for i in range(4)) for j in range(4)]+[tuple(r) for r in H]
 out=set()
 for n in ns:
  c=min(n,tuple(-x for x in n))
  out.add(c)
 return sorted(out)

def signature(v,ns):
 active=[]
 for n in ns:
  z=2*sum(Q(n[i])*v[i] for i in range(4))
  if z.denominator==1: active.append(n)
 return tuple(active)

def main():
 for name,(H,a) in MODELS.items():
  ns=families(H); vertices=set()
  for p,q in edges_fn(H):
   vertices.add(torus(p));vertices.add(torus(q))
  regular=singular=0; rank_hist={}
  for v in vertices:
   sig=signature(v,ns); r=rank(sig)
   rank_hist[r]=rank_hist.get(r,0)+1
   # rank 3: minimal incidence expected for a 1-stratum endpoint;
   # rank 4: genuine zero-dimensional intersection candidate.
   if r>=4:singular+=1
   else:regular+=1
  # Check involution maps the set of endpoint classes to itself.
  image={torus(base["affine"](H,a,v)) for v in vertices}
  assert image==vertices,(name,len(vertices),len(image))
  print(f"{name}: {len(vertices)} endpoint classes; incidence-rank histogram {dict(sorted(rank_hist.items()))}; "
        f"rank-4-or-higher candidates {singular}; lower-rank classes {regular}.")
 print("PASS: endpoint classes are invariant under the affine involution.")
 print("Rank >=4 is an incidence-based singular-vertex candidate, not a complete CW classification.")
 print("Boundary cuts and maximal torus-edge concatenation remain separately unresolved.")

if __name__=="__main__":main()
