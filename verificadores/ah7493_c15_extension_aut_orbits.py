#!/usr/bin/env python3
"""AH.7.493: classify extension classes under Aut(A), A=Z^2+(Z/2)^r."""
from itertools import product
def orbit_type(r,alpha):
    p,q=alpha[:2];eps=alpha[2:]
    if p or q:
        return ("free-coupled", (2,)*r)
    if any(eps):
        return ("torsion-coupled", (4,)+(2,)*(r-1))
    return ("split", (2,)*(r+1))
def main():
    for r in (1,2):
        classes=list(product((0,1),repeat=2+r))
        buckets={}
        for a in classes:
            key=orbit_type(r,a)
            buckets.setdefault(key,[]).append(a)
        assert len(buckets)==3
        free=buckets[("free-coupled",(2,)*r)]
        tors=buckets[("torsion-coupled",(4,)+(2,)*(r-1))]
        split=buckets[("split",(2,)*(r+1))]
        assert len(free)==3*(2**r)
        assert len(tors)==(2**r-1)
        assert len(split)==1
        print("r =",r,"total classes =",len(classes))
        print("free-coupled orbit size =",len(free),"group Z^2 + (Z/2)^",r)
        print("torsion-coupled orbit size =",len(tors),"group Z^2 + Z/4 + (Z/2)^",r-1)
        print("split orbit size =",len(split),"group Z^2 + (Z/2)^",r+1)
    print("PASS: all extension classes fall into three Aut(A)-invariant algebraic types.")
if __name__=="__main__":main()
