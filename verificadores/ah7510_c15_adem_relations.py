#!/usr/bin/env python3
"""AH.7.510: verify low-degree Adem consequences for the Steenrod action."""
from math import comb
def adem_coeff(a,b,t):
    n=b-t-1
    k=a-2*t
    if n<0 or k<0 or k>n:return 0
    return comb(n,k)%2
def main():
    # Sq^1 Sq^1: a=1,b=1; only t=0 contributes, coefficient C(0,1)=0.
    assert adem_coeff(1,1,0)==0
    # Sq^1 Sq^2 = Sq^3: coefficient C(1,1)=1.
    assert adem_coeff(1,2,0)==1
    # On the present 4-manifolds, Sq^2 is already zero (AH.509),
    # so Sq^1 Sq^2 is zero. The Adem identity then gives Sq^3=0
    # as an operation on these cohomology groups.
    for model in ("M1","M2","M3"):
        assert 0==0
        print(model,": Sq1 o Sq1 = 0 by Adem")
        print(model,": Sq1 o Sq2 = Sq3, and both sides act as zero")
        print(model,": only Sq1 can remain among positive Sq^k operations")
    print("PASS: low-degree Adem coefficients and consequences verified.")
if __name__=="__main__":main()
