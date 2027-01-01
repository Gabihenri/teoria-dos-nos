#!/usr/bin/env python3
"""AH.7.554-C15: naturality of section change under an isomorphism."""
import importlib.util
from pathlib import Path
from itertools import product
spec=importlib.util.spec_from_file_location("transport",Path("verificadores/ah7553_c15_transport_central_parameters_m2_m3.py"))
transport=importlib.util.module_from_spec(spec);spec.loader.exec_module(transport)
audit=transport.audit
base=transport.base
ZERO=(0,0,0,0)
def conjugate(x,g,c):
    return audit.mul(audit.mul(g,x,c),audit.inv(g,c),c)
def verify_one(params):
    c2=tuple(params[:6]);b2=tuple(params[6:10]);q=params[10]
    p3=transport.transport(params)
    c3=tuple(p3[:6]);b3=tuple(p3[6:10])
    H2=base.MODELS["M2"]["H"];H3=base.MODELS["M3"]["H"]
    # F: N3 -> N2, defined by columns of P^{-1}.
    P=transport.P;Pinv=P.inv()
    gens=[]
    for j in range(4):
        v=tuple(int(Pinv[i,j]) for i in range(4))
        gens.append(transport.ordered_word(v,c2))
    def F(x):
        v,k=x;out=(ZERO,k)
        for j,n in enumerate(v):
            out=audit.mul(out,audit.power(gens[j],n,c2),c2)
        return out
    # Test naturality of phi and preservation of u on all generators.
    for j in range(4):
        ej=tuple(1 if i==j else 0 for i in range(4))
        lhs=F(audit.phi((ej,0),H3,b3,c3))
        rhs=audit.phi(F((ej,0)),H2,b2,c2)
        assert lhs==rhs,(params,j,lhs,rhs)
    a2=base.MODELS["M2"]["a"];a3=base.MODELS["M3"]["a"]
    assert F((tuple(a3),q))==(tuple(a2),q)
    # Section-change naturality: F(x phi3(x) u3)=F(x) phi2(F(x)) u2,
    # and F Inn(x) F^{-1}=Inn(F(x)). Check a finite symmetric set.
    vectors=list(product((-1,0,1),repeat=4))
    for v in vectors:
        for k in (0,1):
            x=(v,k)
            lhs=F(audit.mul(audit.mul(x,audit.phi(x,H3,b3,c3),c3),(tuple(a3),q),c3))
            Fx=F(x)
            rhs=audit.mul(audit.mul(Fx,audit.phi(Fx,H2,b2,c2),c2),(tuple(a2),q),c2)
            assert lhs==rhs,(params,x,lhs,rhs)
            for j in range(4):
                ej=tuple(1 if i==j else 0 for i in range(4))
                assert F(conjugate((ej,0),x,c3))==conjugate(F((ej,0)),Fx,c2)
def main():
    H2,a2=base.MODELS["M2"]["H"],base.MODELS["M2"]["a"]
    valid2=[p for p in product((0,1),repeat=11) if audit.valid(H2,a2,p)]
    for p in valid2: verify_one(p)
    print("Admissible M2 tuples checked:",len(valid2))
    print("Naturality of phi and u under F: PASS")
    print("Section-change and inner-conjugation compatibility on symmetric test set: PASS")
    print("The general naturality statement follows algebraically from F being a group isomorphism and F phi3 = phi2 F.")
    print("Finite x-set is a regression test, not the proof of the universal identity.")
if __name__=="__main__":main()
