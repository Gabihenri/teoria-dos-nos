#!/usr/bin/env python3
"""Exact polynomial identities for the real subfield of Q(zeta_7).

The logarithmic determinant is a floating-point diagnostic only. It is not
used to claim that the displayed units form a fundamental unit basis.
"""
import cmath
import math

def trim(a):
    while len(a)>1 and a[-1]==0:
        a.pop()
    return a

def add(a,b):
    n=max(len(a),len(b))
    return trim([(a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0)
                 for i in range(n)])

def sub(a,b):
    n=max(len(a),len(b))
    return trim([(a[i] if i<len(a) else 0)-(b[i] if i<len(b) else 0)
                 for i in range(n)])

def mul_x(a):
    return [0]+a

def recurrence_s(n):
    s0=[2]
    if n==0: return s0
    s1=[0,1]
    if n==1: return s1
    for _ in range(1,n):
        s0,s1=s1,sub(mul_x(s1),s0)
    return s1

def poly_mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):
            out[i+j]+=x*y
    return trim(out)

def self_test():
    s7=recurrence_s(7)
    lhs=sub(s7,[2])
    f=[-1,-2,1,1]  # x^3+x^2-2x-1
    rhs=poly_mul([-2,1],poly_mul(f,f)) # (x-2) f(x)^2
    assert lhs==rhs, (lhs,rhs)
    # beta = alpha^2 - 2 is the conjugate zeta^2 + zeta^-2.
    z=cmath.exp(2j*math.pi/7)
    alpha=z+z.conjugate()
    beta=z**2+z.conjugate()**2
    assert abs(beta-(alpha**2-2))<1e-12
    roots=[2*math.cos(2*math.pi*j/7) for j in (1,2,3)]
    assert abs(math.prod(roots)-1)<1e-12
    beta_roots=[2*math.cos(4*math.pi*j/7) for j in (1,2,3)]
    la=[math.log(abs(x)) for x in roots]
    lb=[math.log(abs(x)) for x in beta_roots]
    det=la[0]*lb[1]-la[1]*lb[0]
    print("S7(x)-2 coefficients:",lhs)
    print("f(x)=x^3+x^2-2x-1; norm(alpha)=1")
    print("alpha embeddings:",[f"{x:.12f}" for x in roots])
    print("beta embeddings:",[f"{x:.12f}" for x in beta_roots])
    print("log determinant diagnostic:",f"{det:.12f}")
    print("Exact polynomial checks passed; unit-basis claim not made.")

if __name__=="__main__":
    self_test()
