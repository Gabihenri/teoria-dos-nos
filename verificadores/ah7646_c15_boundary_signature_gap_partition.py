#!/usr/bin/env python3
"""AH.7.646-C15: classify common vertices by exact boundary-facet signature and gap sign."""
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7640_c15_compare_rank4_vertices.py"))
models=base["models"]; mv=base["mv"]; Pinv=base["Pinv"]; PTinv=base["PTinv"]
clipped_planes=base["clipped_planes"]; canon=base["canon"]; vertex_data=base["vertex_data"]
H2=models["M2"][0]; H3=models["M3"][0]
axes=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
trans_normals=tuple(mv(PTinv,n) for n in axes+tuple(tuple(r) for r in H2))
std_normals=axes+tuple(tuple(r) for r in H3)
boundary={canon(tuple(2*x for x in row),k) for row in Pinv for k in (0,2)}
transported=clipped_planes(trans_normals)|boundary
standard=clipped_planes(std_normals)|boundary
vt,mt=vertex_data(transported); vs,ms=vertex_data(standard)
common=vt&vs

def signature(x):
    z=mv(Pinv,x)
    return tuple((i,side) for i,value in enumerate(z) for side in (0,1) if value==side)

hist={}
for x in common:
    sig=signature(x)
    delta=mt[x]-ms[x]
    sign="positive" if delta>0 else "equal" if delta==0 else "negative"
    hist[(sig,sign)]=hist.get((sig,sign),0)+1
print("Exact boundary-signature / gap-sign histogram:")
for (sig,sign),count in sorted(hist.items()):
    print(f"{sig or 'interior'} | {sign}: {count}")
print("Distinct boundary signatures:",len({sig for sig,sign in hist}))
print("Vertices:",len(common))
totals={s:sum(n for (sig,t),n in hist.items() if t==s) for s in ("positive","equal","negative")}
print("Global sign totals:",totals)
assert len(common)==67
assert sum(hist.values())==67
assert totals=={"positive":57,"equal":9,"negative":1}
assert all(len(sig)<=4 for sig,sign in hist)
print("PASS: exact disjoint signature partition reconciles all 67 common vertices.")
print("Scope: finite common rank-four vertices and adapted-domain facet signatures only; no complete face-poset or global topology claim.")
