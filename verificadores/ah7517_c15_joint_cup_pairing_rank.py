#!/usr/bin/env python3
"""AH.7.517: joint cup-pairing rank on commutator and UCT-Tor bar cycles."""
import importlib.util
from pathlib import Path
p=Path("verificadores/ah7516_c15_bar_tor_cycles.py")
spec=importlib.util.spec_from_file_location("ah7516",p)
bar=importlib.util.module_from_spec(spec);spec.loader.exec_module(bar)
EXPECTED_H2_F2={"M1":6,"M2":4,"M3":4}
def rank2(rows):
    a=[list(r) for r in rows]
    if not a:return 0
    m,n=len(a),len(a[0]); rank=0
    for col in range(n):
        pivot=next((i for i in range(rank,m) if a[i][col]),None)
        if pivot is None:continue
        a[rank],a[pivot]=a[pivot],a[rank]
        for i in range(m):
            if i!=rank and a[i][col]:
                a[i]=[x^y for x,y in zip(a[i],a[rank])]
        rank+=1
        if rank==m:break
    return rank
def comm_cycle(H,a,i,j):
    ei=tuple(1 if k==i else 0 for k in range(4))
    ej=tuple(1 if k==j else 0 for k in range(4))
    ti,tj=bar.T(ei),bar.T(ej)
    tii,tjj=bar.T(bar.negv(ei)),bar.T(bar.negv(ej))
    C=bar.word_chain(H,a,(ti,tj,tii,tjj))
    bar.chain_add(C,{(ti,tii):1},-1)
    bar.chain_add(C,{(tj,tjj):1},-1)
    assert bar.boundary(H,a,C)=={}
    return C
def evalrow(C,chars):
    return tuple(bar.eval_cup(C,x,y) for x in chars for y in chars)
def main():
    pairs=tuple((i,j) for i in range(4) for j in range(i+1,4))
    for name,d in bar.MODELS.items():
        H,a=d["H"],d["a"]; chars=d["chars"]
        cycles=[comm_cycle(H,a,i,j) for i,j in pairs]
        rels=[bar.relation_chain(H,a,"translation",j) for j in range(4)]
        rels.append(bar.relation_chain(H,a,"square"))
        for c,z in d["torsion"]:
            C={}
            for j,n in enumerate(c):
                if n:bar.chain_add(C,rels[j],n)
            b=bar.boundary(H,a,C)
            target={}
            for j,n in enumerate(z):
                if n:target[bar.T(tuple(1 if k==j else 0 for k in range(4)))]=2*n
            if z[4]:target[(bar.ZERO,1)]=2*z[4]
            assert b==target
            cycles.append(C)
        rows=[evalrow(C,chars) for C in cycles]
        rank=rank2(rows)
        print(name,": cycles =",len(cycles),"; pairing rank =",rank,
              "; expected dim H2(F2) =",EXPECTED_H2_F2[name])
        for idx,row in enumerate(rows):
            print("  cycle",idx,":",row)
        assert rank<=EXPECTED_H2_F2[name]
        # Full rank would certify these cycles are independent in H_2.
        if rank==EXPECTED_H2_F2[name]:
            print(name,": cup-pairing separates all expected H2 dimensions.")
        else:
            print(name,": cup pairings do not yet certify a full H2 basis.")
    print("PASS: all cycles are bar cycles or mod-2 reductions of half-relator chains; pairing ranks computed exactly.")
if __name__=="__main__":main()
