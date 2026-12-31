#!/usr/bin/env python3
"""AH.7.494: explicit Aut(A)-action on Ext classes, A=Z^2 (+) (Z/2)^r."""
from itertools import product
def mat2_gl():
    mats=[]
    for a,b,c,d in product((0,1),repeat=4):
        if (a*d-b*c)%2:mats.append(((a,b),(c,d)))
    return mats
def matr_gl(r):
    if r==1:return [((1,),)]
    return [((1,0),(0,1)),((0,1),(1,0)),((1,1),(0,1)),((1,0),(1,1)),((0,1),(1,1)),((1,1),(1,0))]
def mv(A,x):
    return tuple(sum(A[i][j]*x[j] for j in range(len(x)))%2 for i in range(len(A)))
def act(alpha,P,Q,C):
    x=alpha[:2];e=alpha[2:]
    px=mv(P,x)
    qe=mv(Q,e)
    ce=mv(C,x) if C else (0,)*len(e)
    return px+tuple((qe[i]+ce[i])%2 for i in range(len(e)))
def zero_matrix(r):return tuple((0,0) for _ in range(r))
def all_C(r):return [tuple(rows) for rows in product(product((0,1),repeat=2),repeat=r)]
def orbits(r):
    unseen=set(product((0,1),repeat=2+r));out=[]
    for seed in sorted(unseen):
        if seed not in unseen:continue
        orb=set()
        for P in mat2_gl():
            for Q in matr_gl(r):
                for C in all_C(r):
                    orb.add(act(seed,P,Q,C))
        unseen-=orb;out.append((seed,orb))
    return out
def main():
    for r in (1,2):
        os=orbits(r)
        sizes=sorted((len(o) for _,o in os),reverse=True)
        assert sizes==sorted((3*(2**r),2**r-1,1),reverse=True),(r,sizes)
        assert len(os)==3
        print("r =",r,"orbit sizes =",sizes)
        for seed,orb in os:
            free=seed[:2]!=(0,0);tors=seed[2:]!=(0,)*r
            if free: typ="free-coupled"
            elif tors:typ="torsion-coupled"
            else:typ="split"
            print(" ",typ,"representative",seed,"size",len(orb))
    print("PASS: explicit block-automorphism action yields exactly three orbits.")
if __name__=="__main__":main()
