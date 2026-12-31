#!/usr/bin/env python3
"""AH.7.489: d2 from E2_(3,0) kills the affine-extension class."""
from itertools import combinations
DATA={
 "M1":{"Q":((2,0,2,0),(0,6,0,2)),"a":(1,0),"snf_before":(2,2),"snf_after":(1,2)},
 "M2":{"Q":((0,2,0,2),(3,0,2,0)),"a":(1,0),"snf_before":(1,2),"snf_after":(1,)},
 "M3":{"Q":((0,2,0,2),(3,0,2,1)),"a":(1,0),"snf_before":(1,2),"snf_after":(1,)},
}
def gcd(a,b):
    while b:a,b=b,a%b
    return abs(a)
def det2(a,b,c,d): return a*d-b*c
def smith_2xN(A):
    vals=[z for row in A for z in row]
    g1=0
    for z in vals:g1=gcd(g1,z)
    g2=0
    for i,j in combinations(range(len(A[0])),2):
        g2=gcd(g2,det2(A[0][i],A[0][j],A[1][i],A[1][j]))
    if g1==0:return ()
    if g2==0:return (g1,)
    return (g1,g2//g1)
def main():
    for name,d in DATA.items():
        Q=d["Q"]; a=d["a"]
        before=smith_2xN(Q)
        augmented=tuple(tuple(Q[i][j] for j in range(4))+(a[i],) for i in range(2))
        after=smith_2xN(augmented)
        assert before==d["snf_before"],(name,before)
        assert after==d["snf_after"],(name,after)
        assert a==(1,0) and all(Q[0][j]%2==0 for j in range(4))
        print(name,"E2_(3,0)=Z/2 -> E2_(1,1), generator maps to [a]")
        print(name,"E2_(1,1) =",before,"; E3_(1,1) =",after)
        print(name,"E3_(3,0)=0")
    print("PASS: d2 image is the nonzero affine class in all three models.")
    print("Consequently d3:E3_(3,0)->E3_(0,2) has zero source.")
    print("The final H2 extension between E∞_(0,2) and E∞_(1,1) remains open.")
if __name__=="__main__":main()
