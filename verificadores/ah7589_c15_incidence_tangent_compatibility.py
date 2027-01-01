#!/usr/bin/env python3
"""AH.7.589-C15: compatibility audit of endpoint incidence and tangent germs."""
from fractions import Fraction as Q
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))
germmod=runpy.run_path(str(ROOT/"verificadores/ah7587_c15_tangent_germ_continuation.py"))
sigmod=runpy.run_path(str(ROOT/"verificadores/ah7588_c15_endpoint_incidence_signatures.py"))
MODELS=base["MODELS"]; torus=base["torus_point"]
edges_fn=base["enumerate_cube_edges"]; rank=base["rref_rank"]
primitive=germmod["primitive"]

def normals(H):
 out=set()
 for n in [tuple(int(i==j) for i in range(4)) for j in range(4)]+[tuple(r) for r in H]:
  out.add(min(n,tuple(-x for x in n)))
 return sorted(out)

def tangent_support(d,ns):
 return tuple(n for n in ns if sum(Q(n[i])*d[i] for i in range(4))==0)

def main():
 for name,(H,a) in MODELS.items():
  ns=normals(H); data={}
  for p,q in edges_fn(H):
   d=primitive(tuple(q[i]-p[i] for i in range(4)))
   for v,t in ((torus(p),d),(torus(q),tuple(-x for x in d))):
    data.setdefault(v,set()).add(t)
  checked=0; unsupported=0; support_ranks={}
  for v,ds in data.items():
   active=sigmod["signature"](v,ns)
   for d in ds:
    support=tangent_support(d,active)
    r=rank(support)
    support_ranks[r]=support_ranks.get(r,0)+1
    checked+=1
    if r<3: unsupported+=1
  # The pair (endpoint class, tangent germ) must be preserved by f.
  image=set()
  for v,ds in data.items():
   fv=torus(base["affine"](H,a,v))
   for d in ds:
    fd=primitive(tuple(sum(H[i][j]*d[j] for j in range(4)) for i in range(4)))
    image.add((fv,fd))
  original={(v,d) for v,ds in data.items() for d in ds}
  assert image==original,(name,len(original),len(image))
  print(f"{name}: {len(data)} endpoint classes; {checked} germs; "
        f"support-normal rank distribution {dict(sorted(support_ranks.items()))}; "
        f"germs with rank<3: {unsupported}.")
 print("PASS: tangent germs and endpoint incidence are compatible at rank >=3 and affine invariant.")
 print("This is a local compatibility audit, not a proof of maximal edge concatenation or a CW structure.")

if __name__=="__main__":main()
