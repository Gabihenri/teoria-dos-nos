#!/usr/bin/env python3
"""AH.7.648-C15: exact multiplicity-gap values by boundary codimension."""
from contextlib import redirect_stdout
from io import StringIO
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
with redirect_stdout(StringIO()):
    data=runpy.run_path(str(ROOT/"verificadores/ah7646_c15_boundary_signature_gap_partition.py"))
hist=data["hist"]
# Reconstruct the exact gap distribution from the AH.646 partition's sign classes
# is insufficient for magnitudes; recover source multiplicities from its shared setup.
base=runpy.run_path(str(ROOT/"verificadores/ah7640_c15_compare_rank4_vertices.py"))
mv=base["mv"]; Pinv=base["Pinv"]; PTinv=base["PTinv"]; clipped_planes=base["clipped_planes"]
canon=base["canon"]; vertex_data=base["vertex_data"]; models=base["models"]
H2=models["M2"][0]; H3=models["M3"][0]
axes=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
trans_normals=tuple(mv(PTinv,n) for n in axes+tuple(tuple(r) for r in H2))
std_normals=axes+tuple(tuple(r) for r in H3)
boundary={canon(tuple(2*x for x in row),k) for row in Pinv for k in (0,2)}
transported=clipped_planes(trans_normals)|boundary
standard=clipped_planes(std_normals)|boundary
vt,mt=vertex_data(transported); vs,ms=vertex_data(standard)
common=vt&vs
by_codim={}
for x in common:
    z=mv(Pinv,x)
    codim=sum(value in (0,1) for value in z)
    delta=mt[x]-ms[x]
    row=by_codim.setdefault(codim,{"vertices":0,"gaps":{}})
    row["vertices"]+=1
    row["gaps"][delta]=row["gaps"].get(delta,0)+1
print("Codimension | delta histogram (transported minus M3) | vertices")
for codim in range(5):
    row=by_codim[codim]
    print(codim,"|",dict(sorted(row["gaps"].items())),"|",row["vertices"])
assert sum(row["vertices"] for row in by_codim.values())==67
assert {k:sum(row["gaps"].get(k,0) for row in by_codim.values()) for k in (-3,-2,-1,0,1,2,3)} == {-3:0,-2:0,-1:1,0:9,1:17,2:25,3:15}
print("PASS: exact signed-gap magnitude distributions reconcile all 67 common vertices.")
print("Scope: finite common rank-four vertices only; no complete face-poset or global topology claim.")
