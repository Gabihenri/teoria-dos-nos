#!/usr/bin/env python3
"""AH.7.547-C15: audit realized subgroups of F2^2 in the class-two ansatz."""
import importlib.util
from itertools import product
from collections import Counter
from pathlib import Path
spec=importlib.util.spec_from_file_location("audit544",Path("verificadores/ah7544_c15_stabilizer_subgroups.py"))
audit544=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit544)
audit=audit544.audit
base=audit544.base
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

def subgroup(H,a,p,B):
    c,b,q=p[:6],p[6:10],p[10]
    S=set()
    for m,n in RESIDUES:
        v=tuple(m*B[0][i]+n*B[1][i] for i in range(4))
        if not central(v,c): continue
        z=audit.mul((v,0),audit.phi((v,0),H,b,c),c)
        assert z[0]==(0,0,0,0)
        if z[1]==0:S.add((m,n))
    return frozenset(S)

def main():
    all_subgroups=[
      frozenset({(0,0)}),
      frozenset({(0,0),(1,0)}),
      frozenset({(0,0),(0,1)}),
      frozenset({(0,0),(1,1)}),
      frozenset(RESIDUES)
    ]
    frequencies={name:Counter() for name in base.MODELS}
    totals=Counter()
    for name,d in base.MODELS.items():
        H,a=d["H"],d["a"];B=KERNELS[name]
        for p in product((0,1),repeat=11):
            if not audit.valid(H,a,p):continue
            S=subgroup(H,a,p,B)
            assert S in all_subgroups
            frequencies[name][tuple(sorted(S))]+=1
            totals[name]+=1
        print(name,"relation-valid tuples =",totals[name])
        print(name,"realized subgroup patterns =",dict(frequencies[name]))
        print(name,"realized subgroup types =",len(frequencies[name]),"of 5")
    union=set()
    for counter in frequencies.values():union.update(counter)
    print("union of realized patterns across models =",len(union),"of 5")
    print("missing abstract subgroup patterns =",[tuple(sorted(s)) for s in all_subgroups if tuple(sorted(s)) not in union])
    print("PASS: all computed stabilizers are among the five abstract subgroups of F2^2.")
    print("Counts concern only the finite relation-valid class-two ansatz, not all extensions or H^2.")

if __name__=="__main__":main()
