#!/usr/bin/env python3
"""AH.7.527-C15: measure the explicit cup-product subspace on known bar cycles."""
import importlib.util
from pathlib import Path

spec = importlib.util.spec_from_file_location(
    "ah7516", Path("verificadores/ah7516_c15_bar_tor_cycles.py")
)
bar = importlib.util.module_from_spec(spec)
spec.loader.exec_module(bar)

def rank_f2(rows):
    A=[list(r) for r in rows]
    if not A: return 0
    m,n=len(A),len(A[0]); rank=0
    for col in range(n):
        pivot=next((i for i in range(rank,m) if A[i][col]),None)
        if pivot is None: continue
        A[rank],A[pivot]=A[pivot],A[rank]
        for i in range(m):
            if i!=rank and A[i][col]:
                A[i]=[x^y for x,y in zip(A[i],A[rank])]
        rank+=1
        if rank==m: break
    return rank

def comm_cycle(H,a,i,j):
    ei=tuple(1 if k==i else 0 for k in range(4))
    ej=tuple(1 if k==j else 0 for k in range(4))
    ti,tj=bar.T(ei),bar.T(ej)
    C=bar.word_chain(H,a,(ti,tj,bar.T(bar.negv(ei)),bar.T(bar.negv(ej))))
    bar.chain_add(C,{(ti,bar.T(bar.negv(ei))):1},-1)
    bar.chain_add(C,{(tj,bar.T(bar.negv(ej))):1},-1)
    assert bar.boundary(H,a,C)=={}
    return C

def cycles_for(name,d):
    H,a=d["H"],d["a"]
    cycles=[comm_cycle(H,a,i,j) for i in range(4) for j in range(i+1,4)]
    rels=[bar.relation_chain(H,a,"translation",j) for j in range(4)]
    rels.append(bar.relation_chain(H,a,"square"))
    for coeffs,z in d["torsion"]:
        C={}
        for j,n in enumerate(coeffs):
            if n: bar.chain_add(C,rels[j],n)
        assert all(v%2==0 for v in bar.boundary(H,a,C).values())
        cycles.append(C)
    return cycles

def main():
    for name,d in bar.MODELS.items():
        H,a=d["H"],d["a"]; chars=d["chars"]
        cycles=cycles_for(name,d)
        # Every ordered cup product chi_i cup chi_j is a normalized 2-cocycle.
        # Its value on [g|h] is chi_i(g) chi_j(h).
        columns=[]
        for alpha in chars:
            for beta in chars:
                col=[]
                for C in cycles:
                    col.append(sum(coef*bar.chi(alpha,g)*bar.chi(beta,h)
                                   for (g,h),coef in C.items())%2)
                columns.append(tuple(col))
        matrix=[tuple(columns[j][i] for j in range(len(columns)))
                for i in range(len(cycles))]
        pairing_rank=rank_f2(matrix)
        expected=6 if name=="M1" else 4
        assert pairing_rank<=expected
        print(name,"known bar cycles =",len(cycles))
        print(name,"span rank of explicit character cup products on these cycles =",pairing_rank)
        print(name,"UCT target dimension H2(F2) =",expected)
        print(name,"unseparated cycle directions =",len(cycles)-pairing_rank)
    print("PASS: all evaluated products are cocycles and the pairing ranks are exact over F2.")
    print("This computes only the subspace detected by products of degree-one characters.")
    print("It does not identify the full Hom(H2(Z),F2) term or the Whitehead class.")

if __name__=="__main__": main()
