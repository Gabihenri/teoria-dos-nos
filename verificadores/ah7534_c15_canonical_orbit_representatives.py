#!/usr/bin/env python3
"""AH.7.534-C15: canonical representatives and stabilizers of corrected lift orbits."""
import importlib.util
from itertools import product
from pathlib import Path
spec=importlib.util.spec_from_file_location("orbits",Path("verificadores/ah7532_c15_survivor_gauge_orbits.py"))
orbits=importlib.util.module_from_spec(spec);spec.loader.exec_module(orbits)

def main():
    U=list(product((0,1),repeat=4))
    for name,d in orbits.audit.base.MODELS.items():
        H,a=d["H"],d["a"]
        survivors={p for p in product((0,1),repeat=11) if orbits.audit.valid(H,a,p)}
        unseen=set(survivors);records=[]
        for p in sorted(survivors):
            if p not in unseen:continue
            images={orbits.transform(p,H,a,u) for u in U}
            assert images<=survivors
            stabilizer=[u for u in U if orbits.transform(p,H,a,u)==p]
            assert len(images)*len(stabilizer)==len(U)
            unseen-=images
            records.append((p,len(images),len(stabilizer)))
        assert not unseen
        print(name,"canonical orbit representatives (c[6], b[4], q):")
        for p,size,stab in records:
            print(" ",p,"orbit_size =",size,"stabilizer_size =",stab)
        print(name,"representative_count =",len(records))
    print("PASS: deterministic lexicographic representatives and orbit-stabilizer identity.")
    print("Representatives classify only the corrected lift-change action within the class-two ansatz.")

if __name__=="__main__":main()
