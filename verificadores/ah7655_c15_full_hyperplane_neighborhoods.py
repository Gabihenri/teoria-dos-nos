#!/usr/bin/env python3
"""AH.7.655-C15: full vertex-set neighborhoods of clipped hyperplanes."""
from pathlib import Path
import runpy
from collections import Counter, defaultdict

ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7640_c15_compare_rank4_vertices.py"))
Q=base["Q"];models=base["models"];mv=base["mv"];Pinv=base["Pinv"];PTinv=base["PTinv"]
clipped_planes=base["clipped_planes"];canon=base["canon"];vertex_data=base["vertex_data"]
H2,H3=models["M2"][0],models["M3"][0]
axes=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
tn=tuple(mv(PTinv,n) for n in axes+tuple(tuple(r) for r in H2))
sn=axes+tuple(tuple(r) for r in H3)
boundary={canon(tuple(2*x for x in row),k) for row in Pinv for k in (0,2)}
Tp=clipped_planes(tn)|boundary
Sp=clipped_planes(sn)|boundary
vt,mt=vertex_data(Tp);vs,ms=vertex_data(Sp)
common=vt&vs
assert (len(vt),len(vs),len(common))==(126,155,67)

def incident(x,p,planes):
 return sum(p[0][i]*x[i] for i in range(4))==Q(p[1],2)
def classes(planes,vertices):
 groups=defaultdict(list)
 for p in planes:
  neighborhood=tuple(sorted(x for x in vertices if incident(x,p,planes)))
  groups[neighborhood].append(p)
 hist=Counter(len(v) for v in groups.values())
 return groups,hist
tg,th=classes(Tp,vt)
sg,sh=classes(Sp,vs)
print("Transported vertices:",len(vt))
print("Transported hyperplanes:",len(Tp))
print("Transported distinct full neighborhoods:",len(tg))
print("Transported full-neighborhood class histogram:",dict(sorted(th.items())))
print("Transported hyperplanes in non-singleton classes:",sum(n for n in th if n>1 for _ in range(th[n])))
print("Standard vertices:",len(vs))
print("Standard hyperplanes:",len(Sp))
print("Standard distinct full neighborhoods:",len(sg))
print("Standard full-neighborhood class histogram:",dict(sorted(sh.items())))
print("Standard hyperplanes in non-singleton classes:",sum(n for n in sh if n>1 for _ in range(sh[n])))
assert sum(len(v) for v in tg.values())==len(Tp)
assert sum(len(v) for v in sg.values())==len(Sp)
assert all(len(neighborhood)<=len(vt) for neighborhood in tg)
assert all(len(neighborhood)<=len(vs) for neighborhood in sg)
print("PASS: full vertex-set neighborhood classes exhaust both clipped hyperplane families.")
print("Scope: exact plane neighborhoods in each separately specified finite arrangement; no automorphism group or topological equivalence is inferred.")
