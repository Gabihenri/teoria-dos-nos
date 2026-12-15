#!/usr/bin/env python3
"""Exact audit of rational mildness and PBW ranks; no integral torsion claim."""
from fractions import Fraction
from itertools import product
ORDER = {'z': 0, 'y': 1, 'x': 2}  # x > y > z
def key(w): return tuple(ORDER[c] for c in w)
def overlap(u,v): return any(u[-k:] == v[:k] for k in range(1,min(len(u),len(v))))
def mobius(n):
    x,count,p=n,0,2
    while p*p<=x:
        if x%p==0:
            count+=1; x//=p
            if x%p==0: return 0
            while x%p==0: x//=p
        p+=1
    if x>1: count+=1
    return -1 if count%2 else 1
def main():
    rho1={'xyz':1,'xzy':-1,'yzx':-1,'zyx':1}
    rho2={'yzx':1,'yxz':-1,'zxy':-1,'xzy':1}
    leaders=[max(rho1,key=key),max(rho2,key=key)]
    assert leaders==['xyz','xzy']
    assert rho1[leaders[0]]==rho2[leaders[1]]==1
    for u,v in product(leaders,repeat=2): assert not overlap(u,v)
    assert leaders[0] not in leaders[1] and leaders[1] not in leaders[0]
    N=9; h=[Fraction(0)]*(N+1); h[0]=Fraction(1)
    for n in range(1,N+1): h[n]=3*h[n-1]-(2*h[n-3] if n>=3 else 0)
    c=[Fraction(0)]*(N+1)
    for n in range(1,N+1): c[n]=n*h[n]-sum(c[k]*h[n-k] for k in range(1,n))
    phi={}
    for n in range(1,N+1):
        v=sum(mobius(n//d)*c[d] for d in range(1,n+1) if n%d==0)/n
        assert v.denominator==1; phi[n]=int(v)
    assert phi=={1:3,2:3,3:6,4:12,5:30,6:65,7:162,8:381,9:940}
    print('Lie initial forms: PASS')
    print('Order x>y>z; leading words:',leaders)
    print('No proper overlaps/inclusions: PASS')
    print('Hilbert coefficients:',[int(v) for v in h])
    print('Logarithmic coefficients:',[int(v) for v in c[1:]])
    print('Rational LCS ranks:',phi)
    print('Integral torsion-freeness: NOT CLAIMED')
if __name__=='__main__': main()
