#!/usr/bin/env python3
"""AH.7.528-C15: audit the precise scope of character-cup representatives."""
import importlib.util
from pathlib import Path

spec=importlib.util.spec_from_file_location(
    "ah7527",Path("verificadores/ah7527_c15_explicit_cup_product_subspace.py"))
mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod)
bar_spec=importlib.util.spec_from_file_location(
    "ah7516",Path("verificadores/ah7516_c15_bar_tor_cycles.py"))
bar=importlib.util.module_from_spec(bar_spec);bar_spec.loader.exec_module(bar)

def rank_f2(rows):
    A=[list(r) for r in rows]
    if not A:return 0
    m,n=len(A),len(A[0]);r=0
    for j in range(n):
        p=next((i for i in range(r,m) if A[i][j]),None)
        if p is None:continue
        A[r],A[p]=A[p],A[r]
        for i in range(m):
            if i!=r and A[i][j]:
                A[i]=[x^y for x,y in zip(A[i],A[r])]
        r+=1
        if r==m:break
    return r

def main():
    expected={"M1":6,"M2":4,"M3":4}
    for name,d in bar.MODELS.items():
        # Exhaust all ordered pairs from the complete stored basis of characters.
        chars=d["chars"]
        assert len(set(chars))==len(chars)
        products=[(a,b) for a in chars for b in chars]
        # For every triple in a deterministic generating sample, verify
        # d(alpha cup beta)=0 directly from the character homomorphism law.
        samples=[bar.ID]
        for i in range(4):
            for n in (-2,-1,1,2):
                v=tuple(n if j==i else 0 for j in range(4))
                samples.extend((bar.T(v),(v,1)))
        samples.extend([((1,1,0,0),0),((0,1,1,0),1),((1,0,0,1),1)])
        for alpha,beta in products:
            for g in samples:
                for h in samples:
                    for k in samples:
                        gh=bar.mul(d["H"],d["a"],g,h)
                        hk=bar.mul(d["H"],d["a"],h,k)
                        # d(a cup b)(g,h,k)=a(h)b(k)-a(gh)b(k)
                        # +a(g)b(hk)-a(g)b(h), all in F2.
                        value=(bar.chi(alpha,h)*bar.chi(beta,k)
                               +bar.chi(alpha,gh)*bar.chi(beta,k)
                               +bar.chi(alpha,g)*bar.chi(beta,hk)
                               +bar.chi(alpha,g)*bar.chi(beta,h))%2
                        assert value==0,(name,alpha,beta,g,h,k,value)
        cycles=mod.cycles_for(name,d)
        columns=[]
        for alpha,beta in products:
            columns.append(tuple(sum(c*bar.chi(alpha,g)*bar.chi(beta,h)
                                     for (g,h),c in C.items())%2 for C in cycles))
        matrix=[tuple(columns[j][i] for j in range(len(columns)))
                for i in range(len(cycles))]
        rank=rank_f2(matrix)
        print(name,"characters =",len(chars),"ordered cup candidates =",len(products))
        print(name,"pairing rank =",rank,"UCT dimension =",expected[name])
        print(name,"strict rank gap relative to UCT dimension =",expected[name]-rank)
        assert rank=={"M1":5,"M2":2,"M3":2}[name]
        assert expected[name]-rank=={"M1":1,"M2":2,"M3":2}[name]
    print("PASS: all stored character-pair cup cocycles satisfy the sampled coboundary identity.")
    print("The rank gap is a limitation of this tested family/pairing, not a proof of missing H2 classes.")
    print("No central-extension class or Whitehead class is claimed.")

if __name__=="__main__":main()
