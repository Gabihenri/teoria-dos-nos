#!/usr/bin/env python3
"""AH.7.541-C15: stabilizer of a fixed section normal form."""
import importlib.util
from itertools import product
from pathlib import Path
spec=importlib.util.spec_from_file_location("audit",Path("verificadores/ah7531_c15_full_class2_relation_audit.py"))
audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)
base=audit.base
ZERO=(0,0,0,0)

def central(x,c):
    for j in range(4):
        ej=tuple(int(i==j) for i in range(4))
        if audit.comm(x,(ej,0),c)!=(ZERO,0):
            return False
    return True

def main():
    for name,d in base.MODELS.items():
        H,a=d["H"],d["a"]
        count=0;stab=0
        for p in product((0,1),repeat=11):
            if not audit.valid(H,a,p):continue
            c,b,q=p[:6],p[6:10],p[10]
            admissible=[]
            for v in product((-1,0,1),repeat=4):
                for k in (0,1):
                    x=(v,k)
                    if central(x,c) and audit.mul(x,audit.phi(x,H,b,c),c)==((0,0,0,0),0):
                        admissible.append(x)
            # Identity always belongs to the stabilizer.
            assert ((0,0,0,0),0) in admissible
            stab+=len(admissible);count+=1
        print(name,": admissible extension parameters =",count)
        print(name,": total stabilizer elements found in bounded audit window =",stab)
    print("PASS: exact criterion tested on v_i in {-1,0,1}, k in F2.")
    print("Structural criterion for preserving both fixed action and fixed factor: x in Z(N_c) and x phi(x)=1.")
    print("The bounded enumeration is not a proof that the full stabilizer is finite or exhausted.")
    print("AH.530 generator-lift gauge changes are not automatically identical to this section stabilizer.")

if __name__=="__main__":main()
