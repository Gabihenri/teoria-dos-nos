#!/usr/bin/env python3
"""AH.7.533-C15: derive the exact affine F2 constraints from the corrected class-two law."""
import importlib.util
from itertools import product
from pathlib import Path
spec=importlib.util.spec_from_file_location("audit",Path("verificadores/ah7531_c15_full_class2_relation_audit.py"))
audit=importlib.util.module_from_spec(spec);spec.loader.exec_module(audit)

def equations_from_predicate(H,a):
    zero=(0,)*11
    def residual(p):
        c=p[:6];b=p[6:10]
        out=[]
        # Exact commutator-preservation residuals.
        for idx,(i,j) in enumerate(audit.base.PAIRS):
            ei=tuple(int(k==i) for k in range(4));ej=tuple(int(k==j) for k in range(4))
            got=audit.comm(audit.phi((ei,0),H,b,c),audit.phi((ej,0),H,b,c),c)
            out.append((got[1]^c[idx])&1)
        # Exact phi^2(t_j) versus conjugation by t^a.
        ta=(a,0);tai=audit.inv(ta,c)
        for j in range(4):
            ej=tuple(int(k==j) for k in range(4))
            lhs=audit.phi(audit.phi((ej,0),H,b,c),H,b,c)
            rhs=audit.mul(audit.mul(ta,(ej,0),c),tai,c)
            out.append((lhs[1]^rhs[1])&1)
            out.extend((lhs[0][i]-rhs[0][i])&1 for i in range(4))
        # s commutes with s^2.
        got=audit.phi((a,0),H,b,c)
        target=(a,0)
        out.append(got[1]&1)
        out.extend((got[0][i]-target[0][i])&1 for i in range(4))
        return tuple(out)
    base=residual(zero)
    cols=[]
    for k in range(11):
        p=[0]*11;p[k]=1
        cols.append(tuple(x^y for x,y in zip(residual(tuple(p)),base)))
    # Confirm the residual is affine-linear on all 2^11 tuples.
    for p in product((0,1),repeat=11):
        predicted=tuple(base[r]^sum(cols[k][r]*p[k] for k in range(11))%2 for r in range(len(base)))
        assert predicted==residual(p), "relation residual is not affine-linear"
    rows=[]
    for r in range(len(base)):
        rows.append(tuple(cols[k][r] for k in range(11))+(base[r],))
    return rows

def rank_f2(rows):
    A=[list(row) for row in rows];m=len(A);n=11;r=0
    for j in range(n):
        p=next((i for i in range(r,m) if A[i][j]),None)
        if p is None:continue
        A[r],A[p]=A[p],A[r]
        for i in range(m):
            if i!=r and A[i][j]:A[i]=[x^y for x,y in zip(A[i],A[r])]
        r+=1
        if r==m:break
    return r

def main():
    for name,d in audit.base.MODELS.items():
        rows=equations_from_predicate(d["H"],d["a"])
        rank=rank_f2(rows)
        solutions=[p for p in product((0,1),repeat=11) if all((sum(rows[r][k]*p[k] for k in range(11))+rows[r][11])%2==0 for r in range(len(rows)))]
        exact=[p for p in product((0,1),repeat=11) if audit.valid(d["H"],d["a"],p)]
        assert set(solutions)==set(exact)
        print(name,"affine constraints extracted =",len(rows),"rank =",rank,"solution dimension =",11-rank)
        print(name,"exact relation-valid tuples =",len(exact))
        print(name,"all exact relations captured by derived affine system = YES")
    print("PASS: corrected group-law relations are affine-linear over F2 and exactly reproduced.")
    print("This validates only the stated class-two presentation ansatz.")

if __name__=="__main__":main()
