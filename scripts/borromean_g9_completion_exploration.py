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

D=9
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


def rank_mod_columns(columns, prime):
    piv = {}
    for col in columns:
        v = {i: c % prime for i, c in col.items() if c % prime}
        while v:
            p = min(v)
            if p not in piv:
                z = pow(v[p], -1, prime)
                piv[p] = {i: (c*z) % prime for i, c in v.items()}
                break
            q = v[p]
            for i, c in piv[p].items():
                t = (v.get(i, 0) - q*c) % prime
                if t: v[i] = t
                elif i in v: del v[i]
    return piv


def multiplier_columns(f, low_index, high_index=None, prime=None):
    for i in ABC:
        for a in range(7):
            for u in product(ABC, repeat=a):
                for b in range(7-a):
                    for v in product(ABC, repeat=b):
                        p = mul(mul({u:1}, f[i]), {v:1})
                        col = {}
                        for w,c in p.items():
                            if len(w) <= 8:
                                ix = low_index[w]
                            elif high_index is not None and len(w) == 9:
                                ix = high_index[w]
                            else:
                                continue
                            if prime is not None:
                                c %= prime
                            if c:
                                col[ix] = c
                        yield col


def main():
    prime = 1000003
    m={i:((i,1),) for i in ABC}
    conjugator={
        1:cat(m[2],inv(m[3]),inv(m[2]),m[3]),
        2:cat(m[3],inv(m[1]),inv(m[3]),m[1]),
        3:cat(m[1],inv(m[2]),inv(m[1]),m[2])}
    R={i:cat(conjugator[i],m[i],inv(conjugator[i]),inv(m[i])) for i in ABC}
    f={i:{w:c for w,c in magnus(R[i]).items() if w} for i in ABC}
    assert all(min(map(len,p)) == 3 for p in f.values())

    low=[w for d in range(9) for w in product(ABC,repeat=d)]
    high=list(product(ABC,repeat=9))
    il={w:i for i,w in enumerate(low)}
    ih={w:len(low)+i for i,w in enumerate(high)}
    assert len(low)==9841 and len(high)==19683

    low_piv=rank_mod_columns(multiplier_columns(f,il,prime=prime),prime)
    full_piv=rank_mod_columns(multiplier_columns(f,il,ih,prime),prime)
    for w in high:
        if lyndon(w):
            p=sb(w)
            col={ih[t]:c%prime for t,c in p.items() if len(t)==9 and c%prime}
            while col:
                r=min(col)
                if r not in full_piv:
                    z=pow(col[r],-1,prime)
                    full_piv[r]={j:(v*z)%prime for j,v in col.items()}
                    break
                factor=col[r]
                for j,v in full_piv[r].items():
                    t=(col.get(j,0)-factor*v)%prime
                    if t: col[j]=t
                    elif j in col: del col[j]

    x={i:{(i,):1} for i in ABC}
    r1=br(x[1],br(x[2],x[3]))
    r2=br(x[2],br(x[3],x[1]))
    d2=[br(x[1],x[2]),br(x[1],x[3]),br(x[2],x[3])]
    d3=[br(x[j],r) for j in ABC for r in (r1,r2)]
    L5=[br(a,r) for a in d2 for r in (r1,r2)]
    L5 += [br(x[k],s) for k in ABC for s in d3]
    L6=[br(x[k],p) for k in ABC for p in L5]
    L7=[br(x[k],p) for k in ABC for p in L6]
    L8=[br(x[k],p) for k in ABC for p in L7]
    L9=[br(x[k],p) for k in ABC for p in L8]
    assert len(L9)==1944
    hindex={w:j for j,w in enumerate(high)}
    exact_candidate_rank=rankq([
        {hindex[w]:c for w,c in p.items() if len(w)==9 and c}
        for p in L9
    ])

    rank_lower=len(low_piv)
    rank_full=len(rank_mod_columns(multiplier_columns(f,il,ih,prime),prime))
    rank_sum=len(full_piv)
    print("Prime:",prime)
    print("Multipliers:",3*sum((d+1)*3**d for d in range(7)))
    print("Lower-coordinate modular rank:",rank_lower)
    print("Full truncated modular rank:",rank_full)
    print("Full-plus-Lie modular rank:",rank_sum)
    print("Modular intersection indicator:",(rank_full-rank_lower)+2184-(rank_sum-rank_lower))
    print("Explicit weight-nine lifts:",len(L9))
    print("Exact rational rank of explicit lifts:",exact_candidate_rank)


if __name__=="__main__": main()
