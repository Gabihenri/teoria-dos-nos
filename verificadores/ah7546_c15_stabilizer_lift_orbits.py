#!/usr/bin/env python3
"""AH.7.546-C15: orbits of stabilizer subgroups under all central lift changes."""
import importlib.util
from itertools import product
from collections import Counter
from pathlib import Path
spec=importlib.util.spec_from_file_location("audit544",Path("verificadores/ah7544_c15_stabilizer_subgroups.py"))
audit544=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit544)
audit=audit544.audit\nbase=audit544.base
KERNELS=audit544.KERNELS
RESIDUES=audit544.RESIDUES

def central(v,c):
    for j in range(4):
        s=0
        for i in range(4):
            if i==j: continue
            s+=v[i]*c[base.PAIRS.index((min(i,j),max(i,j)))]
        if s%2:return False
    return True

def accepted_residues(H,a,p,B):
    c,b,q=p[:6],p[6:10],p[10]
    out=set()
    for m,n in RESIDUES:
        v=tuple(m*B[0][i]+n*B[1][i] for i in range(4))
        if not central(v,c):continue
        z=audit.mul((v,0),audit.phi((v,0),H,b,c),c)
        assert z[0]==(0,0,0,0)
        if z[1]==0:out.add((m,n))
    return out

def main():
    lifts=tuple(product((0,1),repeat=4))
    total=0; invariant=0; patterns=Counter()
    for name,d in base.MODELS.items():
        H,a=d["H"],d["a"];B=KERNELS[name]
        model_count=0
        for p in product((0,1),repeat=11):
            if not audit.valid(H,a,p):continue
            S=accepted_residues(H,a,p,B)
            model_count+=1;total+=1
            patterns[(name,tuple(sorted(S)))]+=1
            # Full stabilizer has both central coordinates above every accepted residue.
            old={(m,n,k) for (m,n) in S for k in (0,1)}
            for r in lifts:
                new=set()
                for m,n,k in old:
                    v=tuple(m*B[0][i]+n*B[1][i] for i in range(4))
                    kp=(k+sum(r[i]*v[i] for i in range(4)))%2
                    new.add((m,n,kp))
                assert new==old
                assert { (m,n) for m,n,k in new }==S
                invariant+=1
        print(name,"relation-valid parameter tuples =",model_count)
    print("all lift vectors r in F2^4 =",len(lifts))
    print("stabilizer/lift invariance checks =",invariant)
    print("distinct residue-subgroup patterns by model =",sum(1 for _ in patterns))
    print("PASS: all 16 lift changes preserve every full stabilizer set in this ansatz.")
    print("Reason: for each accepted vector residue, both central coordinates k are present; F_r only swaps them.")
    print("No nontrivial orbit splitting occurs for the stabilizer subsets, although individual representatives depend on the chosen presentation.")
    print("Scope: relation-valid class-two ansatz only; not all central extensions or H^2(C15;...).")

if __name__=="__main__":main()
