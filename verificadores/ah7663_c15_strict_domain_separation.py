#!/usr/bin/env python3
"""AH.7.663-C15: exact strict separation certificates for hyperplanes missing the adapted domain."""
from pathlib import Path
import runpy
from itertools import product
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]
d=runpy.run_path(str(ROOT/"verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py"))
base=d["base"];Q=d["Q"];P=base["P"];mv=d["mv"]
Tp,Sp=d["Tp"],d["Sp"];vt,vs=d["vt"],d["vs"]
corners={mv(P,b) for b in product((0,1),repeat=4)}
assert len(corners)==16
def incident(x,p):
 return sum(p[0][i]*x[i] for i in range(4))==Q(p[1],2)
def certificate(p):
 vals=[sum(p[0][i]*x[i] for i in range(4))-Q(p[1],2) for x in corners]
 lo,hi=min(vals),max(vals)
 if hi<0:return ("below",lo,hi)
 if lo>0:return ("above",lo,hi)
 if lo==0 and hi==0:return ("contains-domain",lo,hi)
 if lo<=0<=hi:return ("cuts-domain",lo,hi)
 raise AssertionError("unclassified")
def audit(label,planes,vertices):
 empty=[p for p in planes if not any(incident(x,p) for x in vertices)]
 certs={p:certificate(p) for p in empty}
 hist=Counter(c[0] for c in certs.values())
 print(label,"no-rank-four-incidence hyperplanes:",len(empty))
 print(label,"strict-separation direction histogram:",dict(sorted(hist.items())))
 for side in ("below","above"):
  vals=[(c[1],c[2]) for c in certs.values() if c[0]==side]
  if vals:print(label,side,"minimum signed margin:",min(-hi if side=="below" else lo for lo,hi in vals))
 assert all(c[0] in ("below","above") for c in certs.values())
 return certs
tc=audit("transported",Tp,vt)
sc=audit("standard",Sp,vs)
assert len(tc)==38 and len(sc)==8
print("PASS: every hyperplane with no rank-four incidence is strictly separated from all 16 domain corners.")
print("Scope: exact affine separation from the closed adapted cube; no claim outside this domain.")
