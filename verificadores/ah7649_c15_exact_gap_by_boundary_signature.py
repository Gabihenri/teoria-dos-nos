#!/usr/bin/env python3
"""AH.7.649-C15: exact signed gap values on each boundary signature."""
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
    key=(signature(x),mt[x]-ms[x])
    hist[key]=hist.get(key,0)+1
print("Boundary signature | exact signed delta | vertices")
for (sig,delta),count in sorted(hist.items()):
    print(f"{sig or 'interior'} | {delta} | {count}")
global_hist={}
for (sig,delta),count in hist.items():
    global_hist[delta]=global_hist.get(delta,0)+count
print("Global exact delta histogram:",dict(sorted(global_hist.items())))
print("Distinct signatures:",len({sig for sig,delta in hist}))
print("Vertices:",len(common))
assert len(common)==67
assert sum(hist.values())==67
assert len({sig for sig,delta in hist})==47
assert global_hist=={-1:1,0:9,1:17,2:25,3:15}
assert all(len(sig)<=4 for sig,delta in hist)
print("PASS: exact signed-gap partition by boundary signature reconciles AH.646 and AH.648.")
print("Scope: finite common rank-four vertices only; no complete face-poset or global topology claim.")
