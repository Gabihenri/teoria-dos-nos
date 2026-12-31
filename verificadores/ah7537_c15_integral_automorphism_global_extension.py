#!/usr/bin/env python3
"""AH.7.537-C15: integral automorphism and generator-to-global extension audit."""
import importlib.util
from itertools import combinations, product
from pathlib import Path
spec=importlib.util.spec_from_file_location("audit",Path("verificadores/ah7531_c15_full_class2_relation_audit.py"))
audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)
base=audit.base

def det(A):
    n=len(A)
    if n==1:return A[0][0]
    return sum(((-1)**j)*A[0][j]*det([row[:j]+row[j+1:] for row in A[1:]]) for j in range(n))

def matmul(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)) for i in range(4))

def col(H,j):return tuple(H[i][j] for i in range(4))
def add(x,y):return tuple(a+b for a,b in zip(x,y))

def main():
    for name,d in base.MODELS.items():
        H,a=d["H"],d["a"]
        determinant=det(H)
        assert determinant in (-1,1),(name,determinant)
        assert matmul(H,H)==tuple(tuple(int(i==j) for j in range(4)) for i in range(4)),name
        assert tuple(sum(H[i][j]*a[j] for j in range(4)) for i in range(4))==a,name
        for p in product((0,1),repeat=11):
            c,b,q=p[:6],p[6:10],p[10]
            # A map on the generators extends to a homomorphism iff it
            # preserves the defining commutator relations; central z fixed.
            for idx,(i,j) in enumerate(combinations(range(4),2)):
                ti=(tuple(int(k==i) for k in range(4)),0)
                tj=(tuple(int(k==j) for k in range(4)),0)
                image_comm=audit.comm(audit.phi(ti,H,b,c),audit.phi(tj,H,b,c),c)
                assert image_comm==((0,0,0,0),c[idx]),(name,p,i,j,image_comm)
            # H unimodular makes the induced map on Z^4 onto; with z fixed
            # and preserved commutators, the resulting endomorphism is an
            # automorphism of the class-two group N_c.
        print(name,": det(H) =",determinant,"; H^2=I; H(a)=a.")
        print(name,": commutator preservation checked for all 2048 parameter tuples.")
    print("PASS: integral automorphism criterion on the class-two presentation.")
    print("The generator relations extend to all elements because both maps are homomorphisms and the t_i,z generate N_c.")
    print("This verifies the automorphism layer only; it does not prove all extension-presentation or H^2 classification claims.")

if __name__=="__main__":main()
