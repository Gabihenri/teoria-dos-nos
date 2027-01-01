#!/usr/bin/env python3
"""AH.7.645-C15: signed multiplicity gaps by individual adapted-domain facet."""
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
# Facets are indexed by adapted coordinates z_i=0 or z_i=1.
facet_counts={}
for i in range(4):
    for side in (0,1):
        vals={"positive":0,"equal":0,"negative":0}
        for x in common:
            z=mv(Pinv,x)
            if z[i] == side:
                delta=mt[x]-ms[x]
                vals["positive" if delta>0 else "negative" if delta<0 else "equal"]+=1
        facet_counts[(i,side)]=vals
print("Per-facet signed multiplicity-gap counts (coordinate, side):",dict(sorted(facet_counts.items())))
for key,vals in sorted(facet_counts.items()):
    print(f"Facet z{key[0]}={key[1]}: positive={vals['positive']}, equal={vals['equal']}, negative={vals['negative']}, incident={sum(vals.values())}")
print("Common vertices:",len(common))
assert len(common)==67
assert all(sum(v.values())>0 for v in facet_counts.values())
assert sum(v["positive"] for v in facet_counts.values()) >= 57
assert sum(v["equal"] for v in facet_counts.values()) >= 9
assert sum(v["negative"] for v in facet_counts.values()) >= 1
print("PASS: each of the eight adapted-domain facets has an exact signed-gap profile.")
print("Note: vertices on multiple facets are counted once per incident facet; totals across facets are not disjoint.")
print("Scope: finite common rank-four vertices only; no complete face-poset or global topology claim.")
