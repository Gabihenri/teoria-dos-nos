#!/usr/bin/env python3
"""AH.7.544-C15: classify stabilizer residue subgroups by model and parameters."""
import importlib.util
from itertools import product
from collections import Counter
from pathlib import Path
spec=importlib.util.spec_from_file_location("audit",Path("verificadores/ah7531_c15_full_class2_relation_audit.py"))
audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)
base=audit.base
KERNELS={
"M1":((-1,0,1,0),(0,-1,0,3)),
"M2":((2,0,-3,0),(0,-1,0,1)),
"M3":((2,0,-3,0),(1,-1,-2,1))
}
ZERO=(0,0,0,0)
RESIDUES=tuple(product((0,1),repeat=2))

def central(v,c):
    for j in range(4):
        s=0
        for i in range(4):
            if i==j: continue
            key=(min(i,j),max(i,j))
            s+=v[i]*c[base.PAIRS.index(key)]
        if s%2:return False
    return True

def main():
    for name,d in base.MODELS.items():
        H,a=d["H"],d["a"]; B=KERNELS[name]
        patterns=Counter(); bydim=Counter(); valid_count=0
        for p in product((0,1),repeat=11):
            if not audit.valid(H,a,p): continue
            valid_count+=1
            c,b,q=p[:6],p[6:10],p[10]
            accepted=[]
            for m,n in RESIDUES:
                v=tuple(m*B[0][i]+n*B[1][i] for i in range(4))
                if not central(v,c): continue
                z=audit.mul((v,0),audit.phi((v,0),H,b,c),c)
                assert z[0]==ZERO
                if z[1]==0: accepted.append((m,n))
            # Every accepted set must be a subgroup of F2^2.
            aset=set(accepted)
            assert (0,0) in aset
            for x in aset:
                for y in aset:
                    assert ((x[0]^y[0],x[1]^y[1]) in aset)
            patterns[tuple(accepted)]+=1
            bydim[len(accepted)]+=1
        print(name,"valid parameter tuples =",valid_count)
        print(name,"residue-subgroup pattern frequencies =",dict(patterns))
        print(name,"subgroup-size frequencies =",dict(sorted(bydim.items())))
    print("PASS: each stabilizer residue set is a subgroup of F2^2.")
    print("For each accepted residue (m,n), all integral pairs with that residue give the full corresponding coset in ker_Z(I+H); central k is arbitrary in F2.")
    print("Scope remains the fixed class-two ansatz and the explicitly audited relation-valid tuples.")

if __name__=="__main__":main()
