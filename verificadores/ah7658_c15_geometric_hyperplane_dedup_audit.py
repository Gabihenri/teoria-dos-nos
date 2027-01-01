#!/usr/bin/env python3
"""AH.7.658-C15: rebuild rank-four arrangements after exact hyperplane deduplication."""
from pathlib import Path
import runpy
from collections import Counter
ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7640_c15_compare_rank4_vertices.py"))
Q=base["Q"];models=base["models"];mv=base["mv"];Pinv=base["Pinv"];PTinv=base["PTinv"]
clipped_planes=base["clipped_planes"];canon=base["canon"];vertex_data=base["vertex_data"]
H2,H3=models["M2"][0],models["M3"][0]
axes=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
tn=tuple(mv(PTinv,n) for n in axes+tuple(tuple(r) for r in H2))
sn=axes+tuple(tuple(r) for r in H3)
boundary={canon(tuple(2*x for x in row),k) for row in Pinv for k in (0,2)}
def key(p):
 n,k=p;n=tuple(Q(x) for x in n);k=Q(k)
 first=next(x for x in n if x)
 return tuple(x/first for x in n),k/(2*first)
def dedup(records):
 out={}
 for p in records:out.setdefault(key(p),p)
 return set(out.values())
def report(name,raw):
 geo=dedup(raw)
 vr,mr=vertex_data(raw)
 vg,mg=vertex_data(geo)
 print(name,"raw equation records:",len(raw))
 print(name,"distinct geometric hyperplanes:",len(geo))
 print(name,"rank-four vertices with raw records:",len(vr))
 print(name,"rank-four vertices after deduplication:",len(vg))
 print(name,"vertices lost after deduplication:",len(vr-vg))
 print(name,"multiplicity histogram after deduplication:",dict(sorted(Counter(mg.values()).items())))
 assert len(geo)<=len(raw)
 assert all(mg[x]==sum(sum(n[i]*x[i] for i in range(4))==Q(k,2) for n,k in geo) for x in vg)
 return geo,vg,mg
Tp_raw=clipped_planes(tn)|boundary
Sp_raw=clipped_planes(sn)|boundary
Tp,vt,mt=report("transported",Tp_raw)
Sp,vs,ms=report("standard",Sp_raw)
common=vt&vs
print("deduplicated common rank-four vertices:",len(common))
print("transported-only:",len(vt-vs))
print("standard-only:",len(vs-vt))
print("PASS: exact geometric-plane deduplication and rank-four vertex recomputation agree.")
print("Scope: finite clipped affine arrangements; no topological equivalence claim.")

# AH.658 audit is intentionally exact and treats scalar multiples as one geometric plane.
