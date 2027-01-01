#!/usr/bin/env python3
"""AH.7.553-C15: exact transport of the class-two data through P."""
import importlib.util
from pathlib import Path
from itertools import product
import sympy as sp
spec=importlib.util.spec_from_file_location("audit531",Path("verificadores/ah7531_c15_full_class2_relation_audit.py"))
audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)
base=audit.base
P=sp.Matrix([[1,0,0,1],[-3,1,-2,0],[-3,0,-1,-2],[0,0,0,1]])
Pinv=P.inv()
ZERO=(0,0,0,0)
def ordered_word(v,c):
    out=(ZERO,0)
    for j,n in enumerate(v):
        ej=tuple(1 if k==j else 0 for k in range(4))
        out=audit.mul(out,audit.power((ej,0),n,c),c)
    return out
def map_m3_to_m2(x,c2):
    # F(t'_j) is the M2 normal-form word with exponent P^{-1} e_j.
    v,k=x
    pre=tuple(int(Pinv[i,j]) for i in range(4) for j in ()) if False else None
    return None
def transport(params):
    c2=tuple(params[:6]);b2=tuple(params[6:10]);q=params[10]
    H2=base.MODELS["M2"]["H"];H3=base.MODELS["M3"]["H"]
    # Images in M2 of the four M3 generators: columns of P^{-1}.
    gens=[]
    for j in range(4):
        v=tuple(int(Pinv[i,j]) for i in range(4))
        gens.append(ordered_word(v,c2))
    # Derive target commutator parameters from the preimages in M2.
    c3=[]
    for i,j in base.PAIRS:
        z=audit.comm(gens[i],gens[j],c2)
        assert z[0]==ZERO
        c3.append(z[1])
    c3=tuple(c3)
    # Verify F respects all class-two defining commutator relations.
    for k,(i,j) in enumerate(base.PAIRS):
        z=audit.comm(gens[i],gens[j],c2)
        assert z==(ZERO,c3[k])
    # Determine b3 from F(phi3(t'_j)) = phi2(F(t'_j)).
    b3=[]
    for j in range(4):
        ej=tuple(1 if k==j else 0 for k in range(4))
        lhs=audit.phi(gens[j],H2,b2,c2)
        # F(t'^H3 e_j) is the ordered product of the images F(t'_k)^H3[k,j].
        # It is NOT generally the canonical M2 word with exponent P^{-1}H3 e_j:
        # reordering the four generator images contributes central commutator terms.
        rhs=(ZERO,0)
        for k in range(4):
            rhs=audit.mul(rhs,audit.power(gens[k],H3[k][j],c2),c2)
        assert lhs[0]==rhs[0],(j,lhs,rhs)
        b3.append((lhs[1]-rhs[1])%2)
    # Check the square element: F(t'^{a3}) = t2^{a2}, with z^q unchanged.
    a2=base.MODELS["M2"]["a"];a3=base.MODELS["M3"]["a"]
    image_a3=(ZERO,0)
    for j,n in enumerate(a3):
        image_a3=audit.mul(image_a3,audit.power(gens[j],n,c2),c2)
    assert image_a3==(tuple(a2),0)
    return c3+tuple(b3)+(q,)
def main():
    H2,a2=base.MODELS["M2"]["H"],base.MODELS["M2"]["a"]
    H3,a3=base.MODELS["M3"]["H"],base.MODELS["M3"]["a"]
    valid2=[p for p in product((0,1),repeat=11) if audit.valid(H2,a2,p)]
    valid3=set(p for p in product((0,1),repeat=11) if audit.valid(H3,a3,p))
    mapped=[transport(p) for p in valid2]
    assert all(p in valid3 for p in mapped)
    assert len(set(mapped))==len(mapped)
    assert set(mapped)==valid3
    print("M2 admissible tuples:",len(valid2))
    print("M3 admissible tuples:",len(valid3))
    print("Transport is injective and surjective on the implemented admissible tuple sets: PASS")
    print("Commutator, automorphism-lift and square-element transport: PASS")
    print("Scope: exact equivalence of the finite class-two presentation ansatz only.")
if __name__=="__main__":main()
