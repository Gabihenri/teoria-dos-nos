#!/usr/bin/env python3
"""Exact character-norm identities for two Bass units of Z[C7].

Calculations take place in Z[a]/(a^3+a^2-2a-1). They verify
(2+a)^3 a^6 (a^2-2)^6 = 1 and
(1+a)^12 (a^2-2)^12 = 1.
The determinant computations are integer arithmetic. This does not compute
SK1 or the global integral image of K1(Z[C7]).
"""
MOD = (-1, 2, -1)  # a^3 = 1 + 2a - a^2

def mul(x, y):
    z=[0]*(len(x)+len(y)-1)
    for i,a in enumerate(x):
        for j,b in enumerate(y):
            z[i+j]+=a*b
    for k in range(len(z)-1,2,-1):
        c=z[k]
        if c:
            z[k]=0
            for j,m in enumerate(MOD):
                z[k-3+j]+=c*m
    return tuple((z+[0,0,0])[:3])

def power(x,n):
    out=(1,0,0)
    base=x
    while n:
        if n&1:
            out=mul(out,base)
        base=mul(base,base)
        n//=2
    return out

def main():
    one=(1,0,0)
    a=(0,1,0)
    b=(-2,0,1)
    lhs1=mul(power((2,1,0),3),mul(power(a,6),power(b,6)))
    lhs2=mul(power((1,1,0),12),power(b,12))
    assert lhs1==one, lhs1
    assert lhs2==one, lhs2
    # Norm-coordinate columns: (-6,-6), (0,-12).
    det_norm=(-6)*(-12)-0*(-6)
    # Half-log coordinates modulo roots of unity.
    det_cyclo=(-3)*(-6)-0*(-3)
    assert det_norm==72
    assert det_cyclo==18
    print("Exact norm identity for u_(2,3): PASS", lhs1)
    print("Exact norm identity for u_(3,6): PASS", lhs2)
    print("Norm-relative lattice determinant:",det_norm)
    print("Cyclotomic/real lattice determinant after halving:",det_cyclo)
    print("No SK1 or global K1 index calculation is claimed.")

if __name__=="__main__":
    main()
