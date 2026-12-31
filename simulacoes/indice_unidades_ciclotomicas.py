#!/usr/bin/env python3
"""Exact identities and Galois action for fundamental units of Q(zeta_7)^+.

The external theorem/table identifying Cohen's pair as fundamental units is
cited in chapter 26. This script verifies only exact algebraic identities
and the automorphism action; it does not independently prove fundamentality.
"""
# Elements are coefficient tuples for 1, a, a^2 in Z[a]/(a^3+a^2-2a-1).
MOD = ( -1, 2, -1 )  # a^3 = 1 + 2a - a^2

def trim(v):
    v=list(v)
    while len(v)>1 and v[-1]==0:
        v.pop()
    return v

def add(x,y):
    n=max(len(x),len(y))
    return trim([(x[i] if i<len(x) else 0)+(y[i] if i<len(y) else 0) for i in range(n)])

def mul(x,y):
    z=[0]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            z[i+j]+=a*b
    # Reduce powers a^k, k >= 3 using a^3 = 1+2a-a^2.
    for k in range(len(z)-1,2,-1):
        c=z[k]
        if c:
            z[k]=0
            for j,m in enumerate(MOD):
                z[k-3+j]+=c*m
    return tuple((z+[0,0,0])[:3])

def sigma(x):
    # sigma(a)=b=a^2-2
    a=(0,1,0)
    b=(-2,0,1)
    a2=mul(a,a)
    return add(add((x[0],0,0), tuple(c*v for c,v in zip(x[1:], (0,0,0)))), (0,0,0)) if False else add(add((x[0],0,0), mul((x[1],0,0), b)), mul((x[2],0,0), mul(b,b)))

def scale(c,x):
    return tuple(c*v for v in x)

def main():
    one=(1,0,0); alpha=(0,1,0)
    beta=(-2,0,1)
    gamma=(1,-1,-1)
    eps1=(-1,1,1)   # a^2+a-1 = -gamma
    eps2=(2,0,-1)   # 2-a^2 = -beta
    assert beta == (-2,0,1)
    assert gamma == (1,-1,-1)
    assert eps1 == scale(-1,gamma)
    assert eps2 == scale(-1,beta)
    assert sigma(alpha) == beta
    assert sigma(beta) == gamma
    assert sigma(gamma) == alpha
    # sigma^2(eps1)=-beta and sigma^2(eps2)=-alpha
    assert sigma(sigma(eps1)) == scale(-1,beta)
    assert sigma(sigma(eps2)) == scale(-1,alpha)
    print("Exact polynomial identities: PASS")
    print("Cyclic Galois action alpha -> beta -> gamma -> alpha: PASS")
    print("sigma^2(Cohen fundamental pair) = (-beta, -alpha): PASS")
    print("Index 1 follows from the cited fundamental-unit theorem/table.")

if __name__ == "__main__":
    main()
