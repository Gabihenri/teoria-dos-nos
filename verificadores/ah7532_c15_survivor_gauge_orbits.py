#!/usr/bin/env python3
"""AH.7.532-C15: orbit enumeration rerun against corrected AH.531 group law."""
import importlib.util
from itertools import product
from pathlib import Path
spec=importlib.util.spec_from_file_location("ah7531",Path("verificadores/ah7531_c15_full_class2_relation_audit.py"))
audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)

def transform(p,H,a,u):
    c=p[:6];b=p[6:10];q=p[10]
    bp=tuple((b[j]+u[j]+sum(H[i][j]*u[i] for i in range(4)))%2 for j in range(4))
    qp=(q+sum(a[i]*u[i] for i in range(4)))%2
    return tuple(c)+bp+(qp,)

def main():
    for name,d in audit.base.MODELS.items():
        H,a=d["H"],d["a"]
        survivors={p for p in product((0,1),repeat=11) if audit.valid(H,a,p)}
        unseen=set(survivors);orbits=[]
        for p in sorted(survivors):
            if p not in unseen:continue
            orbit={transform(p,H,a,u) for u in product((0,1),repeat=4)}
            assert orbit<=survivors, "lift-change action left the relation-valid set"
            assert p in orbit
            unseen-=orbit
            orbits.append(orbit)
        assert not unseen
        sizes=sorted(len(o) for o in orbits)
        print(name,"survivors =",len(survivors),"distinct lift-equivalence orbits =",len(orbits))
        print(name,"orbit sizes =",sizes)
        print(name,"orbit-size sum =",sum(sizes))
        assert sum(sizes)==len(survivors)
    print("PASS: exact orbit partition under all 16 translation-generator lift changes.")
    print("Orbit counts classify only the audited class-two presentation ansatz.")

if __name__=="__main__":main()
