#!/usr/bin/env python3
"""AH.7.549-C15: invariance under integral changes of basis of ker_Z(I+H)."""
import importlib.util
from itertools import product
from collections import Counter
from pathlib import Path
spec=importlib.util.spec_from_file_location("audit544",Path("verificadores/ah7544_c15_stabilizer_subgroups.py"))
audit544=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit544)
audit=audit544.audit;base=audit544.base
RESIDUES=audit544.RESIDUES
# Six determinant +/-1 matrices representing all elements of GL(2,F2).
CHANGES=(
 ((1,0),(0,1)), ((0,1),(1,0)),
 ((1,1),(0,1)), ((1,0),(1,1)),
 ((0,1),(1,1)), ((1,1),(1,0))
)
def basis_change(B,U):
    return tuple(tuple(sum(B[k][i]*U[k][j] for k in range(2)) for i in range(4)) for j in range(2))
def central(v,c):
    for j in range(4):
        if sum(v[i]*c[base.PAIRS.index((min(i,j),max(i,j)))] for i in range(4) if i!=j)%2:return False
    return True
def subgroup(H,a,p,B):
    c,b=p[:6],p[6:10]
    S=set()
    for m,n in RESIDUES:
        v=tuple(m*B[0][i]+n*B[1][i] for i in range(4))
        if not central(v,c):continue
        z=audit.mul((v,0),audit.phi((v,0),H,b,c),c)
        assert z[0]==(0,0,0,0)
        if z[1]==0:S.add((m,n))
    return frozenset(S)
def main():
    total_checks=0
    for name,d in base.MODELS.items():
        H,a=d["H"],d["a"];B=audit544.KERNELS[name]
        size_counts=Counter(); label_counts=Counter()
        for p in product((0,1),repeat=11):
            if not audit.valid(H,a,p):continue
            S=subgroup(H,a,p,B)
            size_counts[len(S)]+=1
            label_counts[tuple(sorted(S))]+=1
            for U in CHANGES:
                B2=basis_change(B,U)
                S2=subgroup(H,a,p,B2)
                # Same integer vectors, re-coordinatized by U mod 2.
                mapped={( (U[0][0]*x[0]+U[0][1]*x[1])%2,
                          (U[1][0]*x[0]+U[1][1]*x[1])%2) for x in S2}
                assert mapped==set(S)
                assert len(S2)==len(S)
                total_checks+=1
        assert size_counts==({1:88,2:36,4:4} if name=="M1" else {1:24,2:36,4:4})
        print(name,"basis-independent subgroup-size frequencies =",dict(sorted(size_counts.items())))
        print(name,"coordinate-labelled frequencies =",dict(label_counts))
        print(name,"GL(2,F2) basis changes tested =",len(CHANGES))
    assert total_checks==(128+64+64)*6
    print("PASS: all six GL(2,F2) basis changes preserve subgroup cardinalities and transport labels covariantly.")
    print("Scope: integral re-basing of the displayed kernel lattice; no claim about all central extensions or H^2.")
if __name__=="__main__":main()
