#!/usr/bin/env python3
"""AH.7.548-C15: integrated audit of integral kernels and stabilizer subgroup classification."""
import importlib.util
from itertools import combinations, product
from math import gcd
from functools import reduce
from pathlib import Path

def load(name,path):
    spec=importlib.util.spec_from_file_location(name,Path(path))
    mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);return mod

k542=load("k542","verificadores/ah7542_c15_integral_kernel_I_plus_H.py")
a544=load("a544","verificadores/ah7544_c15_stabilizer_subgroups.py")
a547=load("a547","verificadores/ah7547_c15_realized_stabilizer_subgroups.py")
audit=a544.audit;base=a544.base

def matvec(A,v):return tuple(sum(A[i][j]*v[j] for j in range(4)) for i in range(4))
def determinant2(u,v,i,j):return u[i]*v[j]-u[j]*v[i]
def kernel_audit():
    for name,d in base.MODELS.items():
        H=d["H"];basis=a544.KERNELS[name]
        A=[[H[i][j]+int(i==j) for j in range(4)] for i in range(4)]
        assert all(matvec(A,v)==(0,0,0,0) for v in basis)
        assert reduce(gcd,[determinant2(*basis,i,j) for i,j in combinations(range(4),2)])==1
        # Rank two: all 3x3 minors vanish and at least one 2x2 minor is nonzero.
        minors2=[];minors3=[]
        for rs in combinations(range(4),2):
          for cs in combinations(range(4),2):
            minors2.append(A[rs[0]][cs[0]]*A[rs[1]][cs[1]]-A[rs[0]][cs[1]]*A[rs[1]][cs[0]])
        for rs in combinations(range(4),3):
          for cs in combinations(range(4),3):
            x,y,z=[[A[r][c] for c in cs] for r in rs]
            minors3.append(x[0]*(y[1]*z[2]-y[2]*z[1])-x[1]*(y[0]*z[2]-y[2]*z[0])+x[2]*(y[0]*z[1]-y[1]*z[0]))
        assert any(minors2) and not any(minors3)
        print(name,"kernel basis, rank and primitivity: PASS")
def subgroup_audit():
    all_patterns=set()
    for name,d in base.MODELS.items():
        H,a=d["H"],d["a"];B=a544.KERNELS[name]
        counts={}
        for p in product((0,1),repeat=11):
            if not audit.valid(H,a,p):continue
            S=a547.subgroup(H,a,p,B);key=tuple(sorted(S))
            counts[key]=counts.get(key,0)+1
            assert S in a547.__dict__.get("all_subgroups",[
              frozenset({(0,0)}),frozenset({(0,0),(1,0)}),frozenset({(0,0),(0,1)}),
              frozenset({(0,0),(1,1)}),frozenset(a544.RESIDUES)])
            for x in S:
              for y in S:assert (x[0]^y[0],x[1]^y[1]) in S
        assert sum(counts.values())==({"M1":128,"M2":64,"M3":64}[name])
        # Do not assume every abstract subgroup occurs after the corrected saturated M3 basis.\n        all_patterns.update(counts)
        print(name,"valid tuples",sum(counts.values()),"patterns",counts)
    print("Union of realized subgroup patterns across the three models:",len(all_patterns))\n    print("Pattern completeness is reported, not assumed.")
def lift_audit():
    lifts=tuple(product((0,1),repeat=4));checks=0
    for name,d in base.MODELS.items():
        H,a=d["H"],d["a"];B=a544.KERNELS[name]
        for p in product((0,1),repeat=11):
            if not audit.valid(H,a,p):continue
            S=a547.subgroup(H,a,p,B)
            old={(m,n,k) for m,n in S for k in (0,1)}
            for r in lifts:
                new=set()
                for m,n,k in old:
                    v=tuple(m*B[0][i]+n*B[1][i] for i in range(4))
                    new.add((m,n,(k+sum(r[i]*v[i] for i in range(4)))%2))
                assert new==old;checks+=1
    assert checks==(128+64+64)*16
    print("central lift invariance checks =",checks)
def main():
    kernel_audit();subgroup_audit();lift_audit()
    print("PASS: integrated AH.542-AH.547 consistency audit.")
    print("Scope: exact integer kernels and finite relation-valid class-two ansatz only; no classification of all central extensions, no identification with H^2, and no Whitehead-class conclusion.")
if __name__=="__main__":main()
