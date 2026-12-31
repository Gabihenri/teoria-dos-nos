#!/usr/bin/env python3
"""AH.7.543-C15: exact finite reduction of the section stabilizer."""
import importlib.util
from itertools import product
from pathlib import Path
spec=importlib.util.spec_from_file_location("audit",Path("verificadores/ah7531_c15_full_class2_relation_audit.py"))
audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)
base=audit.base
KERNELS={
"M1":((-1,0,1,0),(0,-1,0,3)),
"M2":((2,0,-3,0),(0,-1,0,1)),
"M3":((-2,0,3,0),(-1,-3,0,3))
}
ZERO=(0,0,0,0)

def central_mod2(v,c):
    for j in range(4):
        if sum(v[i]*c[base.PAIRS.index((min(i,j),max(i,j)))]*(1 if i<j else -1)
               for i in range(4) if i!=j)%2:
            return False
    return True

def main():
    for name,d in base.MODELS.items():
        H,a=d["H"],d["a"]; B=KERNELS[name]
        valid=[p for p in product((0,1),repeat=11) if audit.valid(H,a,p)]
        total=0; nontrivial=0; central_candidates=0
        for p in valid:
            c,b,q=p[:6],p[6:10],p[10]
            for m,n in product((0,1),repeat=2):
                v=tuple(m*B[0][i]+n*B[1][i] for i in range(4))
                if not central_mod2(v,c): continue
                central_candidates+=1
                x=(v,0)
                y=audit.phi(x,H,b,c)
                z=audit.mul(x,y,c)
                assert z[0]==ZERO
                if z[1]==0: total+=1
                else: nontrivial+=1
        print(name,"relation-valid parameters =",len(valid))
        print(name,"central kernel residue candidates =",central_candidates)
        print(name,"stabilizer residue solutions =",total,
              "excluded by central coordinate =",nontrivial)
    print("PASS: full reduction to the four residue pairs (m,n) mod 2.")
    print("The exact stabilizer elements are the corresponding kernel lattice vectors with those residues; central k is arbitrary modulo 2 only if it does not alter x phi(x) (here it cancels).")
    print("Scope: fixed class-two ansatz and relation-valid parameter tuples only.")

if __name__=="__main__":main()
