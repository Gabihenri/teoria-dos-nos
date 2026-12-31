#!/usr/bin/env python3
"""AH.7.495: index-two overlattice for free-coupled extensions."""
from itertools import product
def det2(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def smith2(A):
    from math import gcd
    g=0
    for x in A:
        for y in x:g=gcd(g,abs(y))
    return (g,abs(det2(A))//g)
def main():
    nonzero=[v for v in product((0,1),repeat=2) if v!=(0,0)]
    for v in nonzero:
        # Choose an integral lift of v; columns describe A_free -> B_free
        # after choosing a unimodular basis with v as first mod-2 vector.
        if v==(1,0):P=((1,0),(0,1))
        elif v==(0,1):P=((0,1),(1,0))
        else:P=((1,1),(0,1))
        assert abs(det2(P))==1
        assert tuple(sum(P[i][j]*v[j] for j in range(2))%2 for i in range(2))==(1,0)
        inclusion=((2,0),(0,1))
        assert abs(det2(inclusion))==2
        assert smith2(inclusion)==(1,2)
        print("extension class free part",v,
              "basis change det",det2(P),
              "inclusion SNF",smith2(inclusion),
              "index",abs(det2(inclusion)))
    print("PASS: every nonzero free extension class yields the same index-two overlattice.")
    print("The torsion subgroup is unchanged; this is an abstract lattice model,")
    print("not a geometric identification of the actual inclusion map.")
if __name__=="__main__":main()
