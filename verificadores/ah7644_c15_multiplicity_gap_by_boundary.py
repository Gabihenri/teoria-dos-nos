#!/usr/bin/env python3
"""AH.7.644-C15: exact multiplicity-gap distribution by boundary stratum."""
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

def stratum(x):
    z=mv(Pinv,x)
    return sum(v==0 or v==1 for v in z)

signed={}
absolute={}
for x in common:
    k=stratum(x)
    delta=mt[x]-ms[x]
    signed[(k,delta)]=signed.get((k,delta),0)+1
    gap=abs(delta)
    absolute[(k,gap)]=absolute.get((k,gap),0)+1

print("Signed multiplicity-gap distribution (stratum, transported-standard):",dict(sorted(signed.items())))
print("Absolute multiplicity-gap distribution (stratum, |difference|):",dict(sorted(absolute.items())))
for k in range(5):
    n=sum(v for (s,d),v in signed.items() if s==k)
    equal=signed.get((k,0),0)
    print(f"Boundary facets {k}: total={n}, equal={equal}, different={n-equal}")
print("Total common vertices:",len(common))
assert len(common)==67
assert sum(signed.values())==67 and sum(absolute.values())==67
assert sum(v for (k,d),v in signed.items() if d==0)==9
assert sum(v for (k,d),v in signed.items() if d!=0)==58
assert sum(v for (k,d),v in signed.items() if k==0)==3
assert sum(v for (k,d),v in signed.items() if k==1)==12
assert sum(v for (k,d),v in signed.items() if k==2)==25
assert sum(v for (k,d),v in signed.items() if k==3)==20
assert sum(v for (k,d),v in signed.items() if k==4)==7
print("PASS: exact signed and absolute multiplicity gaps reconcile with AH.642-AH.643.")
print("Scope: finite common rank-four vertices only; no complete face-poset or global topology claim.")
