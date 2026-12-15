#!/usr/bin/env python3
"""Exact degree-eight filtered Magnus completion for the Borromean rings.
Requires SymPy for the integer Smith normal form. All ranks are exact.
"""
from collections import defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import product
from sympy import Matrix, ZZ
from sympy.matrices.normalforms import smith_normal_form

D=8
ABC=(1,2,3)

def add(a,b):
    z=defaultdict(int)
    for w,c in a.items(): z[w]+=c
    for w,c in b.items(): z[w]+=c
    return {w:c for w,c in z.items() if c}

def scale(a,k): return {w:k*c for w,c in a.items() if k*c}

def mul(a,b):
    z=defaultdict(int)
    for u,cu in a.items():
        for v,cv in b.items():
            if len(u)+len(v)<=D: z[u+v]+=cu*cv
    return {w:c for w,c in z.items() if c}

def br(a,b): return add(mul(a,b),scale(mul(b,a),-1))

def lyndon(w): return all(w<w[i:]+w[:i] for i in range(1,len(w)))

@lru_cache(None)
def sb(w):
    if len(w)==1: return {w:1}
    for k in range(len(w)-1,0,-1):
        u,v=w[:-k],w[-k:]
        if lyndon(v):
            assert lyndon(u) and u<v
            return br(sb(u),sb(v))
    raise AssertionError(w)

def rankq(cols):
    piv={}
    for col in cols:
        v={i:Fraction(c) for i,c in col.items() if c}
        while v:
            p=min(v)
            if p not in piv:
                d=v[p]; piv[p]={i:x/d for i,x in v.items() if x}; break
            q=v[p]
            for i,x in piv[p].items():
                y=v.get(i,Fraction(0))-q*x
                if y: v[i]=y
                elif i in v: del v[i]
    return len(piv)

def cat(*ws): return tuple(x for w in ws for x in w)
def inv(w): return tuple((g,-e) for g,e in reversed(w))
def gc(a,b): return cat(a,b,inv(a),inv(b))

def ml(g,e):
    if e==1: return {():1,(g,):1}
    if e==-1:
        z={():1}
        for d in range(1,D+1): z[(g,)*d]=(-1)**d
        return z
    raise ValueError(e)

def magnus(w):
    z={():1}
    for g,e in w: z=mul(z,ml(g,e))
    return z

def homog(p,d): return {w:c for w,c in p.items() if len(w)==d and c}

def liecoords(p,words,basis):
    rem=dict(p); out=[]
    for w,b in zip(words,basis):
        c=rem.get(w,0); out.append(c)
        if c: rem=add(rem,scale(b,-c))
    assert not rem
    return out

def main():
    m={i:((i,1),) for i in ABC}
    conjugator={
        1:cat(m[2],inv(m[3]),inv(m[2]),m[3]),
        2:cat(m[3],inv(m[1]),inv(m[3]),m[1]),
        3:cat(m[1],inv(m[2]),inv(m[1]),m[2])}
    R={i:cat(conjugator[i],m[i],inv(conjugator[i]),inv(m[i])) for i in ABC}
    f={i:{w:c for w,c in magnus(R[i]).items() if w} for i in ABC}
    assert all(min(map(len,p))==3 for p in f.values())

    mult=[]
    for i in ABC:
        for a in range(6):
            for u in product(ABC,repeat=a):
                for b in range(6-a):
                    for v in product(ABC,repeat=b): mult.append((i,u,v))
    assert len(mult)==6015

    low=[w for d in range(8) for w in product(ABC,repeat=d)]
    high=list(product(ABC,repeat=8))
    il={w:i for i,w in enumerate(low)}
    ih={w:i for i,w in enumerate(high)}
    lc=[]; tc=[]
    for i,u,v in mult:
        p=mul(mul({u:1},f[i]),{v:1})
        a={il[w]:c for w,c in p.items() if len(w)<=7}
        b={len(low)+ih[w]:c for w,c in p.items() if len(w)==8}
        lc.append(a); tc.append({**a,**b})
    rl=rankq(lc); rt=rankq(tc); jdim=rt-rl
    assert (rl,rt,jdim)==(1054,3754,2700)

    lyn=[w for w in high if lyndon(w)]
    assert len(lyn)==810
    lb=[sb(w) for w in lyn]
    lcols=[{len(low)+ih[w]:c for w,c in p.items()} for p in lb]
    rsum=rankq(tc+lcols)-rl
    inter=jdim+len(lyn)-rsum
    assert (rsum,inter)==(3081,429)

    x={i:{(i,):1} for i in ABC}
    r1=br(x[1],br(x[2],x[3])); r2=br(x[2],br(x[3],x[1]))
    d2=[br(x[1],x[2]),br(x[1],x[3]),br(x[2],x[3])]
    d3=[br(x[j],r) for j in ABC for r in (r1,r2)]
    lead5=[br(a,r) for a in d2 for r in (r1,r2)]
    lead5 += [br(x[k],s) for k in ABC for s in d3]
    W5=[gc(gc(m[a],m[b]),R[i]) for a,b in ((1,2),(1,3),(2,3)) for i in (1,2)]
    W5 += [gc(m[k],gc(m[j],R[i])) for k in ABC for j in ABC for i in (1,2)]
    assert len(W5)==24
    for w,p in zip(W5,lead5):
        e=magnus(w)
        assert not any(a and len(a)<5 and c for a,c in e.items())
        assert homog(e,5)==p

    W6=[gc(m[k],w) for k in ABC for w in W5]
    W7=[gc(m[k],w) for k in ABC for w in W6]
    W8=[gc(m[k],w) for k in ABC for w in W7]
    L6=[br(x[k],p) for k in ABC for p in lead5]
    L7=[br(x[k],p) for k in ABC for p in L6]
    L8=[br(x[k],p) for k in ABC for p in L7]
    assert (len(W6),len(W7),len(W8))==(72,216,648)

    cc=[liecoords(p,lyn,lb) for p in L8]
    M=Matrix(810,648,lambda i,j:cc[j][i])
    assert M.rank()==429
    S=smith_normal_form(M,domain=ZZ)
    ds=[abs(int(S[i,i])) for i in range(min(S.rows,S.cols)) if S[i,i]!=0]
    assert len(ds)==429 and all(d==1 for d in ds)
    print("Bilateral multipliers:",len(mult))
    print("Lower constraint rank:",rl)
    print("Truncated ideal rank:",rt)
    print("Associative initial degree-eight dimension:",jdim)
    print("Lyndon basis size:",len(lyn))
    print("Rank of ideal-plus-Lie sum:",rsum)
    print("Lie intersection dimension:",inter)
    print("Normal-closure lifts in weights 5,6,7,8:",len(W5),len(W6),len(W7),len(W8))
    print("All 24 weight-five Magnus leaders verified")
    print("Weight-eight relation matrix rank:",M.rank())
    print("Unit nonzero Smith factors:",len(ds))
    print("Quotient free rank:",len(lyn)-M.rank())

if __name__=="__main__": main()
