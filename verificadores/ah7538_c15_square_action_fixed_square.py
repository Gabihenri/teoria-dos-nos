#!/usr/bin/env python3
"""AH.7.538-C15: exact square-action and fixed-square-vector audit."""
import importlib.util
from itertools import product
from pathlib import Path
spec=importlib.util.spec_from_file_location("audit",Path("verificadores/ah7531_c15_full_class2_relation_audit.py"))
audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)
base=audit.base

def main():
    for name,d in base.MODELS.items():
        H,a=d["H"],d["a"]
        count=0
        central_bits=set()
        for p in product((0,1),repeat=11):
            if not audit.valid(H,a,p):
                continue
            count+=1
            c,b,q=p[:6],p[6:10],p[10]
            ta=(a,0); tai=audit.inv(ta,c)
            # Check phi^2 and conjugation on the four generators separately.
            for j in range(4):
                ej=tuple(int(k==j) for k in range(4))
                lhs=audit.phi(audit.phi((ej,0),H,b,c),H,b,c)
                rhs=audit.mul(audit.mul(ta,(ej,0),c),tai,c)
                assert lhs==rhs,(name,p,j,lhs,rhs)
                central_bits.add(lhs[1])
            # Check phi fixes z and t^a, hence fixes z^q t^a.
            assert audit.phi(((0,0,0,0),1),H,b,c)==((0,0,0,0),1)
            assert audit.phi((a,0),H,b,c)==(a,0)
            assert audit.phi((a,q),H,b,c)==(a,q)
        print(name,": exact relation-compatible tuples =",count)
        print(name,": phi^2=Inn(t^a) on four generators; phi(z)=z; phi(t^a)=t^a.")
        assert count>0
    print("PASS: for every tuple satisfying the complete AH.531 relation predicate, the square-action and fixed-square conditions hold exactly.")
    print("Because phi^2 and Inn(t^a) are homomorphisms agreeing on generators t_i,z, equality extends to all N_c.")
    print("This is conditional on the class-two presentation ansatz and does not classify all central extensions.")

if __name__=="__main__":main()
