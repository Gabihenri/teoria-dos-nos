#!/usr/bin/env python3
"""AH.7.660-C15: recompute incidence fingerprints and plane neighborhoods after deduplication."""
from pathlib import Path
import runpy
from collections import Counter, defaultdict
from math import factorial, prod

ROOT=Path(__file__).resolve().parents[1]
d=runpy.run_path(str(ROOT/"verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py"))
Tp,Sp=d["Tp"],d["Sp"]
vt,vs=d["vt"],d["vs"]
mt,ms=d["mt"],d["ms"]
Q=d["Q"];mv=d["mv"];Pinv=d["Pinv"]
common=vt&vs
assert len(common)==67

def incident(x,p):
 return sum(p[0][i]*x[i] for i in range(4))==Q(p[1],2)
def bcount(x):
 z=mv(Pinv,x)
 return sum(v==0 or v==1 for v in z)
Tdeg={p:sum(incident(x,p) for x in vt) for p in Tp}
Sdeg={p:sum(incident(x,p) for x in vs) for p in Sp}
def fingerprint(x):
 ti=[p for p in Tp if incident(x,p)]
 si=[p for p in Sp if incident(x,p)]
 return (mt[x],ms[x],bcount(x),mt[x]-ms[x],
         tuple(sorted(Tdeg[p] for p in ti)),
         tuple(sorted(Sdeg[p] for p in si)))
fh=Counter(fingerprint(x) for x in common)
print("Common vertices:",len(common))
print("Distinct deduplicated two-sided fingerprints:",len(fh))
print("Fingerprint class-size histogram:",dict(sorted(Counter(fh.values()).items())))
print("Largest fingerprint class:",max(fh.values()))
def plane_classes(planes,vertices):
 groups=defaultdict(list)
 for p in planes:
  nb=tuple(sorted(x for x in vertices if incident(x,p)))
  groups[nb].append(p)
 hist=Counter(len(v) for v in groups.values())
 ambiguous=sum(n*hist[n] for n in hist if n>1)
 return groups,hist,ambiguous
tg,th,ta=plane_classes(Tp,vt)
sg,sh,sa=plane_classes(Sp,vs)
print("Transported planes:",len(Tp),"distinct full neighborhoods:",len(tg))
print("Transported full-neighborhood class histogram:",dict(sorted(th.items())))
print("Transported planes in non-singleton classes:",ta)
print("Standard planes:",len(Sp),"distinct full neighborhoods:",len(sg))
print("Standard full-neighborhood class histogram:",dict(sorted(sh.items())))
print("Standard planes in non-singleton classes:",sa)
print("Residual within-family neighborhood permutation bound:",prod(factorial(len(v)) for v in tg.values())*prod(factorial(len(v)) for v in sg.values()))
assert sum(fh.values())==67
assert sum(len(v) for v in tg.values())==len(Tp)
assert sum(len(v) for v in sg.values())==len(Sp)
assert all(len([p for p in Tp if incident(x,p)])==mt[x] for x in vt)
assert all(len([p for p in Sp if incident(x,p)])==ms[x] for x in vs)
print("PASS: deduplicated incidence fingerprints and full plane neighborhoods are internally consistent.")
print("Scope: finite clipped affine incidence structures; no full automorphism or topological equivalence claim.")
