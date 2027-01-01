#!/usr/bin/env python3
"""AH.7.555-C15: covariance of central generator-lift changes under M3 -> M2."""
import importlib.util
from pathlib import Path
from itertools import product
spec=importlib.util.spec_from_file_location("transport",Path("verificadores/ah7553_c15_transport_central_parameters_m2_m3.py"))
transport=importlib.util.module_from_spec(spec);spec.loader.exec_module(transport)
audit=transport.audit
P=transport.P
Pinv=P.inv()
ZERO=(0,0,0,0)
def mod2(v): return tuple(int(x)%2 for x in v)
def lift(x,r):
    v,k=x
    return (v,(k+sum(r[i]*v[i] for i in range(4)))%2)
def F_builder(c2):
    gens=[]
    for j in range(4):
        v=tuple(int(Pinv[i,j]) for i in range(4))
        gens.append(transport.ordered_word(v,c2))
    def F(x):
        v,k=x;out=(ZERO,k)
        for j,n in enumerate(v):
            out=audit.mul(out,audit.power(gens[j],n,c2),c2)
        return out
    return F
def main():
    for r3 in product((0,1),repeat=4):
        r2=mod2(P.T*__import__("sympy").Matrix(r3))
        # For every relation-admissible M2 parameter tuple, compare F∘lift_r3 and lift_r2∘F.
        H2,a2=transport.base.MODELS["M2"]["H"],transport.base.MODELS["M2"]["a"]
        checked=0
        for p in product((0,1),repeat=11):
            if not audit.valid(H2,a2,p):continue
            F=F_builder(tuple(p[:6]))
            for v in product((-1,0,1),repeat=4):
                for k in (0,1):
                    x=(v,k)
                    assert F(lift(x,r3))==lift(F(x),r2),(r3,r2,p,x)
            checked+=1
        print("r3 =",r3," -> r2 =",r2," admissible structures checked =",checked)
    print("PASS: all 16 central lift changes are transported covariantly.")
    print("Formula: r2 = P^T r3 (mod 2), equivalently r3 = (P^{-1})^T r2 (mod 2).")
    print("The identity is structural: it follows from the exponent map v2=P^{-1}v3.")
    print("Scope: central generator-lift changes in the class-two presentation ansatz.")
if __name__=="__main__":main()
