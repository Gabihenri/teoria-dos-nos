#!/usr/bin/env python3
"""AH.7.525-C15: certify nonzero and independent Bockstein classes by Tor cycles."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "ah7516", Path("verificadores/ah7516_c15_bar_tor_cycles.py")
)
bar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bar)

EXPECTED = {
    "M1": ((0,0,1,0), (0,0,0,1)),
    "M2": ((0,0,1),),
    "M3": ((0,0,1),),
}

def lift(c,g):
    return bar.chi(c,g)

def beta(c,g,h,H,a):
    gh=bar.mul(H,a,g,h)
    numerator=lift(c,g)+lift(c,h)-lift(c,gh)
    assert numerator % 2 == 0
    return numerator//2

def rank_f2(rows):
    if not rows:
        return 0
    A=[list(x) for x in rows]
    m,n=len(A),len(A[0])
    r=0
    for j in range(n):
        p=next((i for i in range(r,m) if A[i][j]),None)
        if p is None:
            continue
        A[r],A[p]=A[p],A[r]
        for i in range(m):
            if i!=r and A[i][j]:
                A[i]=[x^y for x,y in zip(A[i],A[r])]
        r+=1
        if r==m:
            break
    return r

def main():
    for name,data in bar.MODELS.items():
        H,a,chars=data["H"],data["a"],data["chars"]
        rels=[bar.relation_chain(H,a,"translation",j) for j in range(4)]
        rels.append(bar.relation_chain(H,a,"square"))
        cycles=[]
        for coeffs,z in data["torsion"]:
            C={}
            for j,n in enumerate(coeffs):
                if n:
                    bar.chain_add(C,rels[j],n)
            # The integral boundary is 2z, hence C mod 2 is a cycle.
            boundary=bar.boundary(H,a,C)
            assert all(v%2==0 for v in boundary.values())
            cycles.append(C)

        rows=[]
        for C in cycles:
            row=[]
            for c in chars:
                value=sum(n*beta(c,g,h,H,a) for (g,h),n in C.items())%2
                row.append(value)
                # 2 beta = delta(chi_tilde) on every bar 2-simplex.
                for (g,h),_ in C.items():
                    gh=bar.mul(H,a,g,h)
                    assert 2*beta(c,g,h,H,a)==lift(c,g)+lift(c,h)-lift(c,gh)
            rows.append(tuple(row))
        rows=tuple(rows)
        rank=rank_f2(rows)
        assert rows==EXPECTED[name],(name,rows)
        assert rank==len(cycles),(name,"non-independent evaluations",rank)
        assert rank== (2 if name=="M1" else 1)
        print(name,"Bockstein evaluation matrix =",rows)
        print(name,"independent nonzero classes detected =",rank)
        print(name,"each integral Bockstein class is annihilated by 2")

    print("PASS: cochain identity 2 beta = delta(lift), nonzero evaluations, and independence.")
    print("The evaluation proves nontriviality of the mod-2 reductions on the listed cycles.")
    print("No spanning claim for all H^2(F2), and no Whitehead conclusion, is made.")

if __name__=="__main__":
    main()
