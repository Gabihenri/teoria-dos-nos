#!/usr/bin/env python3
"""AH.7.651-C15: finite-vertex stabilizer under explicit rational GL(4,Q) maps."""
from fractions import Fraction as Q
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7640_c15_compare_rank4_vertices.py"))
models=base["models"]; mv=base["mv"]; Pinv=base["Pinv"]; PTinv=base["PTinv"]
clipped_planes=base["clipped_planes"]; canon=base["canon"]; vertex_data=base["vertex_data"]
H2,H3=models["M2"][0],models["M3"][0]
axes=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
trans_normals=tuple(mv(PTinv,n) for n in axes+tuple(tuple(r) for r in H2))
std_normals=axes+tuple(tuple(r) for r in H3)
boundary={canon(tuple(2*x for x in row),k) for row in Pinv for k in (0,2)}
vt,mt=vertex_data(clipped_planes(trans_normals)|boundary)
vs,ms=vertex_data(clipped_planes(std_normals)|boundary)
common=vt&vs
delta={x:mt[x]-ms[x] for x in common}

I=[[Q(int(i==j)) for j in range(4)] for i in range(4)]
D=[r[:] for r in I];D[0][0]=Q(2)
R=[r[:] for r in I];R[0][0]=Q(-1)
S=[r[:] for r in I];S[0][1]=Q(1,2)
T=[r[:] for r in I];T[0][1],T[1][2],T[2][3]=Q(2,3),Q(-3,2),Q(5,4)
C=[[Q(1),Q(1,2),Q(0),Q(0)],[Q(0),Q(1),Q(1,3),Q(0)],[Q(0),Q(0),Q(1),Q(1,5)],[Q(0),Q(0),Q(0),Q(3,2)]]
SW=[[Q(int(j==(1 if i==0 else 0 if i==1 else i))) for j in range(4)] for i in range(4)]
family=[("identity",I),("rational scaling",D),("reflection",R),("coordinate transposition",SW),("half shear",S),("rational triangular shear",T),("rational upper triangular",C)]
def transform(x,A):
    z=mv(Pinv,x)
    zp=tuple(sum(A[i][j]*z[j] for j in range(4)) for i in range(4))
    return mv(base["P"],zp)
print("Common vertices:",len(common))
setwise=[]; gapwise=[]
for label,A in family:
    image={transform(x,A) for x in common}
    is_set=image==common
    is_gap=is_set and all(delta[transform(x,A)]==delta[x] for x in common)
    print(f"{label}: maps_into_common={image<=common}; setwise={is_set}; gap_pointwise={is_gap}; image_size={len(image)}")
    if is_set:setwise.append(label)
    if is_gap:gapwise.append(label)
print("Setwise stabilizers:",setwise)
print("Gap-preserving stabilizers:",gapwise)
assert len(common)==67
assert setwise==["identity"]
assert gapwise==["identity"]
print("PASS: only identity in the seven-map rational family stabilizes the common vertex set.")
print("Scope: seven explicit rational linear maps in adapted coordinates; not all of GL(4,Q), and no global topological conclusion.")
if __name__=="__main__": pass
