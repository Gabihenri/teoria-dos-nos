#!/usr/bin/env python3
"""Exact free-group and degree-three Magnus audit for Borromean relators."""
from collections import defaultdict

def red(w):
    out=[]
    for g,e in w:
        if out and out[-1][0]==g and out[-1][1]==-e: out.pop()
        else: out.append((g,e))
    return tuple(out)
def inv(w): return tuple((g,-e) for g,e in reversed(w))
def mul(*ws): return red(tuple(t for w in ws for t in w))
def comm(a,b): return mul(a,b,inv(a),inv(b))
def padd(*ps):
    d=defaultdict(int)
    for p in ps:
        for w,c in p.items(): d[w]+=c
    return {w:c for w,c in d.items() if c}
def pmul(a,b,N=3):
    d=defaultdict(int)
    for u,cu in a.items():
        for v,cv in b.items():
            if len(u)+len(v)<=N: d[u+v]+=cu*cv
    return {w:c for w,c in d.items() if c}
def letter(g,e,N=3):
    if e==1: return {():1,(g,):1}
    return {():1,**{(g,)*k:(-1)**k for k in range(1,N+1)}}
def magnus(w,N=3):
    p={():1}
    for g,e in w: p=pmul(p,letter(g,e,N),N)
    return p
def homog(p,n): return {w:c for w,c in p.items() if len(w)==n and c}

def main():
    a,b,c=(("m1",1),),(("m2",1),),(("m3",1),)
    R2=comm(comm(c,inv(a)),b)
    R3=comm(comm(a,inv(b)),c)
    R1=comm(comm(b,inv(c)),a)
    expected=[
      tuple((g,e) for g,e in [("m3",1),("m1",-1),("m3",-1),("m1",1),("m2",1),("m1",-1),("m3",1),("m1",1),("m3",-1),("m2",-1)]),
      tuple((g,e) for g,e in [("m1",1),("m2",-1),("m1",-1),("m2",1),("m3",1),("m2",-1),("m1",1),("m2",1),("m1",-1),("m3",-1)]),
      tuple((g,e) for g,e in [("m2",1),("m3",-1),("m2",-1),("m3",1),("m1",1),("m3",-1),("m2",1),("m3",1),("m2",-1),("m1",-1)])]
    assert [R2,R3,R1]==expected
    x,y,z="m2","m1","m3"
    r1={(x,y,z):1,(x,z,y):-1,(y,z,x):-1,(z,y,x):1}
    r2={(z,y,x):1,(z,x,y):-1,(y,x,z):-1,(x,y,z):1}
    obs=[homog(magnus(w),3) for w in (R2,R3,R1)]
    assert obs[0]=={w:-v for w,v in r1.items()}
    assert obs[1]==r2
    assert obs[2]==padd(r1,{w:-v for w,v in r2.items()})
    print("Exact factorizations: PASS")
    print("Magnus degree 3: PASS")
    print("in(R2)=-r1; in(R3)=r2; in(R1)=r1-r2")
    print("Initial Lie ideals over Z coincide: PASS")
    print("No exact normal-closure/Tietze equivalence claimed.")
if __name__=="__main__": main()
