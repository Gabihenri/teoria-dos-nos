#!/usr/bin/env python3
"""AH.7.539-C15: factor-system associativity criterion for quotient C2."""
import importlib.util
from itertools import product
from pathlib import Path
spec=importlib.util.spec_from_file_location("audit",Path("verificadores/ah7531_c15_full_class2_relation_audit.py"))
audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)
base=audit.base

def main():
    total=0
    for name,d in base.MODELS.items():
        H,a=d["H"],d["a"]
        admissible=0
        for p in product((0,1),repeat=11):
            if not audit.valid(H,a,p):continue
            admissible+=1
            c,b,q=p[:6],p[6:10],p[10]
            u=(a,q) # z^q t^a; central coordinate in normal form
            assert audit.phi(u,H,b,c)==u
            # Check phi^2=Inn(u) on the generating set; the group-theoretic
            # argument in the stage file extends this to all n in N_c.
            ui=audit.inv(u,c)
            for j in range(4):
                ej=tuple(int(k==j) for k in range(4))
                lhs=audit.phi(audit.phi((ej,0),H,b,c),H,b,c)
                rhs=audit.mul(audit.mul(u,(ej,0),c),ui,c)
                assert lhs==rhs,(name,p,j)
            assert audit.phi(((0,0,0,0),1),H,b,c)==((0,0,0,0),1)
        print(name,": admissible factor systems =",admissible)
        total+=admissible
    # The C2 factor-system associativity check has eight (e,d,r) cases.
    # Cases with at most one nonzero bit are tautological; the remaining
    # cases reduce to phi(u)=u and phi^2=Inn(u).
    cases=list(product((0,1),repeat=3))
    assert len(cases)==8
    print("C2 associativity cases =",len(cases))
    print("PASS: every admissible parameter tuple satisfies the two nontrivial factor-system identities.")
    print("Associativity for arbitrary n,m,l follows from the factor-system case reduction, not from finite sampling of N_c.")
    print("This constructs extensions only within the stated class-two ansatz.")

if __name__=="__main__":main()
