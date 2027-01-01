#!/usr/bin/env python3
"""AH.7.643-C15: cross-tabulate boundary stratum and incidence-multiplicity agreement."""
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7640_c15_compare_rank4_vertices.py"))
Q=base["Q"]; models=base["models"]; mv=base["mv"]; Pinv=base["Pinv"]; PTinv=base["PTinv"]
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

def stratum(x):
    z=mv(Pinv,x)
    return sum(v==0 or v==1 for v in z)

cross={}
for x in common:
    key=(stratum(x), "equal" if mt[x]==ms[x] else "different")
    cross[key]=cross.get(key,0)+1
print("Cross-tab (boundary facets, multiplicity agreement):",dict(sorted(cross.items())))
for k in range(5):
    eq=cross.get((k,"equal"),0); diff=cross.get((k,"different"),0)
    print(f"Boundary facets {k}: equal={eq}, different={diff}, total={eq+diff}")
print("Total common vertices:",len(common))
assert len(common)==67
assert sum(cross.values())==67
assert sum(v for (k,t),v in cross.items() if t=="equal")==9
assert sum(v for (k,t),v in cross.items() if t=="different")==58
print("PASS: exact cross-tab reconciles boundary strata and multiplicity comparison.")
print("Scope: finite common rank-four vertices only; no complete face-poset or global topology claim.")
