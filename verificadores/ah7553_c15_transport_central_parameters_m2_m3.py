#!/usr/bin/env python3
"""AH.7.553-C15: transport the class-two extension parameters through P."""
import importlib.util
from pathlib import Path
from itertools import product
spec=importlib.util.spec_from_file_location("audit531",Path("verificadores/ah7531_c15_full_class2_relation_audit.py"))
audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)
base=audit.base
P=((1,0,0,1),(-3,1,-2,0),(-3,0,-1,-2),(0,0,0,1))
ZERO=(0,0,0,0)
def matvec(M,v): return tuple(sum(M[i][j]*v[j] for j in range(4)) for i in range(4))
def image_generators(c2,c3):
    # F(t_i^M2) = ordered target normal form with exponent the i-th column of P.
    out=[]
    for i in range(4):
        v=tuple(P[j][i] for j in range(4))
        x=(ZERO,0)
        for j,n in enumerate(v):
            ej=tuple(1 if k==j else 0 for k in range(4))
            x=audit.mul(x,audit.power((ej,0),n,c3),c3)
        out.append(x)
    return out
def map_word(x,gens,c2,c3):
    v,k=x;out=(ZERO,k)
    for i,n in enumerate(v):
        out=audit.mul(out,audit.power(gens[i],n,c3),c3)
    return out
def comm_bit(x,y,c):
    z=audit.comm(x,y,c)
    assert z[0]==ZERO
    return z[1]
def transport(params):
    c2=params[:6];b2=params[6:10];q=params[10]
    c3=[0]*6
    gens=image_generators(c2,c3)
    for k,(i,j) in enumerate(base.PAIRS):
        c3[k]=comm_bit(gens[i],gens[j],c3)
    c3=tuple(c3)
    gens=image_generators(c2,c3)
    H2=base.MODELS["M2"]["H"];H3=base.MODELS["M3"]["H"]
    b3=[]
    for i in range(4):
        ei=tuple(1 if j==i else 0 for j in range(4))
        lhs=map_word(audit.phi((ei,0),H2,b2,c2),gens,c2,c3)
        rhs_vec=tuple(H3[j][i] for j in range(4))
        rhs=(rhs_vec,0)
        # phi3(t_i') = z^b3_i times the canonical target word t'^(H3 e_i)
        # Compute the canonical word's image directly in the target group.
        target=(ZERO,0)
        for j,n in enumerate(rhs_vec):
            ej=tuple(1 if k==j else 0 for k in range(4))
            target=audit.mul(target,audit.power((ej,0),n,c3),c3)
        assert lhs[0]==target[0], (i,lhs,target)
        b3.append((lhs[1]-target[1])%2)
    return tuple(c3)+tuple(b3)+(q,)
def main():
    H2,a2=base.MODELS["M2"]["H"],base.MODELS["M2"]["a"]
    H3,a3=base.MODELS["M3"]["H"],base.MODELS["M3"]["a"]
    valid2=[p for p in product((0,1),repeat=11) if audit.valid(H2,a2,p)]
    valid3=set(p for p in product((0,1),repeat=11) if audit.valid(H3,a3,p))
    mapped=[]
    for p in valid2:
        p3=transport(p)
        assert p3 in valid3, (p,p3)
        mapped.append(p3)
    assert len(set(mapped))==len(mapped)
    assert set(mapped)==valid3
    print("M2 admissible tuples:",len(valid2))
    print("M3 admissible tuples:",len(valid3))
    print("Transport is injective and surjective on the implemented admissible tuple sets: PASS")
    print("All mapped (c,b,q) tuples satisfy the M3 relation audit: PASS")
    print("The map is the coordinate transport induced by P; q is preserved because P a2 = a3.")
    print("Scope: exact equivalence of the finite class-two presentation ansatz only; not a classification of all central extensions.")
if __name__=="__main__":main()
