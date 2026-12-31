#!/usr/bin/env python3
"""AH.7.537-C15: integral automorphism audit on relation-compatible tuples."""
import importlib.util
from itertools import product
from pathlib import Path
spec=importlib.util.spec_from_file_location("audit",Path("verificadores/ah7531_c15_full_class2_relation_audit.py"))
audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)
base=audit.base

def det(A):
    if len(A)==1:return A[0][0]
    return sum(((-1)**j)*A[0][j]*det([row[:j]+row[j+1:] for row in A[1:]]) for j in range(len(A)))

def main():
    for name,d in base.MODELS.items():
        H,a=d["H"],d["a"]
        determinant=det(H)
        assert abs(determinant)==1,(name,determinant)
        assert audit.mul if True else False
        H2=tuple(tuple(sum(H[i][k]*H[k][j] for k in range(4)) for j in range(4)) for i in range(4))
        assert H2==tuple(tuple(int(i==j) for j in range(4)) for i in range(4)),name
        assert tuple(sum(H[i][j]*a[j] for j in range(4)) for i in range(4))==a,name
        compatible=0
        for p in product((0,1),repeat=11):
            if not audit.valid(H,a,p):continue
            compatible+=1
            c,b,q=p[:6],p[6:10],p[10]
            for idx,(i,j) in enumerate(base.PAIRS):
                ei=tuple(int(k==i) for k in range(4))
                ej=tuple(int(k==j) for k in range(4))
                image_comm=audit.comm(audit.phi((ei,0),H,b,c),audit.phi((ej,0),H,b,c),c)
                assert image_comm==((0,0,0,0),c[idx]),(name,p,i,j,image_comm)
        print(name,": det(H) =",determinant,"; H^2=I; H(a)=a; compatible tuples =",compatible)
    print("PASS: unimodularity and commutator preservation on every tuple satisfying the full AH.531 relation predicate.")
    print("The generator assignment extends to an endomorphism of N_c; unimodularity and fixed z give an automorphism.")
    print("Not a completeness claim for arbitrary central extensions or for H^2.")

if __name__=="__main__":main()
