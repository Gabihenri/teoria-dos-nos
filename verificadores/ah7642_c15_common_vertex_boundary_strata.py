#!/usr/bin/env python3
"""AH.7.642-C15: classify common rank-four vertices by adapted-domain boundary."""
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7640_c15_compare_rank4_vertices.py"))
Q=base["Q"]; models=base["models"]; P=base["P"]; mv=base["mv"]
Pinv=base["Pinv"]; PTinv=base["PTinv"]; clipped_planes=base["clipped_planes"]
canon=base["canon"]; vertex_data=base["vertex_data"]
H2=models["M2"][0]; H3=models["M3"][0]
axes=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
trans_normals=tuple(mv(PTinv,n) for n in axes+tuple(tuple(r) for r in H2))
std_normals=axes+tuple(tuple(r) for r in H3)
boundary={canon(tuple(2*x for x in row),k) for row in Pinv for k in (0,2)}
transported=clipped_planes(trans_normals)|boundary
standard=clipped_planes(std_normals)|boundary
vt,_=vertex_data(transported); vs,_=vertex_data(standard)
common=vt&vs

def boundary_count(x):
    z=mv(Pinv,x)
    return sum(v==0 or v==1 for v in z)

counts={k:sum(boundary_count(x)==k for x in common) for k in range(5)}
print("Common rank-four vertices:",len(common))
print("Boundary-facet incidence histogram:",counts)
print("Interior common vertices:",counts[0])
print("Boundary common vertices:",len(common)-counts[0])
assert len(common)==67
assert sum(counts.values())==67
print("PASS: every common vertex classified by exact adapted-domain boundary incidence.")
print("Scope: boundary-stratum classification of common vertices only; no complete face-poset or global topology claim.")
if __name__=="__main__": pass
