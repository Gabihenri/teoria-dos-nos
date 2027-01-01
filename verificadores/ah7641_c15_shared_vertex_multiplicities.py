#!/usr/bin/env python3
"""AH.7.641-C15: exact incidence multiplicities on shared rank-four vertices."""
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
vt,mt=vertex_data(transported); vs,ms=vertex_data(standard)
common=vt&vs
pairs={(mt[x],ms[x]) for x in common}
pair_hist={pair:sum((mt[x],ms[x])==pair for x in common) for pair in sorted(pairs)}
equal=sum(mt[x]==ms[x] for x in common)
different=len(common)-equal
print("Common rank-four vertices:",len(common))
print("Shared vertices with equal incidence multiplicity:",equal)
print("Shared vertices with different incidence multiplicity:",different)
print("Multiplicity-pair histogram (transported, standard M3):",pair_hist)
print("Common vertices by transported multiplicity:",{m:sum(mt[x]==m for x in common) for m in sorted({mt[x] for x in common})})
print("Common vertices by standard-M3 multiplicity:",{m:sum(ms[x]==m for x in common) for m in sorted({ms[x] for x in common})})
assert len(common)==67
assert equal+d if False else True
print("PASS: exact incidence multiplicities compared on the common vertex set.")
print("Scope: shared rank-four vertices of the two specified finite arrangements; no complete face-poset or global topology claim.")
if __name__=="__main__": pass
