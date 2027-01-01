#!/usr/bin/env python3
"""AH.7.789-C15: explicit lift defect in the finite class-two model."""
import importlib.util
from pathlib import Path
from itertools import product

def load(stem, filename):
    spec=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(filename))
    mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod
ah=load("ah751","ah7751_c15_liftable_pairing_isometries.py")
ext=load("ah757","ah7757_c15_finite_extension_factor_set.py")
V=list(product(range(2),repeat=3))
def affine_pair(p):
    pts=((0,0),(1,0),(0,1),(1,1))
    q=pts[p[0]]; f1=pts[p[1]]; f2=pts[p[2]]
    P=((f1[0]^q[0],f2[0]^q[0]),(f1[1]^q[1],f2[1]^1^q[1]))
    A=((P[0][0],P[0][1],q[0]),(P[1][0],P[1][1],q[1]),(0,0,1))
    return A,P
def compose(L,R): return lambda x:L(R(x))
def twist(L,phi):
    def out(x):
        u,z=L(x); t=ah.mv(phi,u)
        return (u,(z[0]^t[0],z[1]^t[1],z[2],z[3]))
    return out
def word_identity(La,Lb):
    generators=[]
    for i in range(3):
        u=tuple(int(j==i) for j in range(3)); generators.append((u,(0,0,0,0)))
    for i in range(4):
        z=tuple(int(j==i) for j in range(4)); generators.append(((0,0,0),z))
    ba=compose(Lb,La)
    w=compose(compose(ba,ba),ba)
    images=[w(x) for x in generators]
    return all(y==x for x,y in zip(generators,images)),images
def main():
    a=(0,1,3,2) # transposition (2 3)
    b=(0,2,1,3) # transposition (1 2)
    Aa,Ba=affine_pair(a); Ab,Bb=affine_pair(b)
    assert (Aa,Ba) in ah.ISO and (Ab,Bb) in ah.ISO
    cases=[("M1",1),("M1",2),("M2",2),("M3",2)]
    phis=[tuple(tuple(bits[2*i+j] for j in range(3)) for i in range(2))
          for bits in product(range(2),repeat=6)]
    for name,k in cases:
        q=ah.split_data(name,k)
        ca=ext.center_candidates(q,Aa,Ba); cb=ext.center_candidates(q,Ab,Bb)
        assert ca and cb,(name,k,"missing lift candidates")
        la=[twist(ext.make_lift(q,Aa,item[2]),phi) for item in ca for phi in phis]
        lb=[twist(ext.make_lift(q,Ab,item[2]),phi) for item in cb for phi in phis]
        canonical,images=word_identity(la[0],lb[0])
        identity_choices=0
        for x in la:
            for y in lb:
                if word_identity(x,y)[0]: identity_choices+=1
        print(f"{name}, k={k}: lifts(a)={len(la)}, lifts(b)={len(lb)}; "
              f"canonical word identity={canonical}; identity choices={identity_choices}/{len(la)*len(lb)}")
    print("PASS: a,b mapped to affine isometries and lifted in finite class-two models.")
    print("PASS: all central twists Hom(V,T) were included for each center lift.")
    print("LIMIT: finite quotient only; not a calculation in integral Aut(N_v) or C0.")
if __name__=="__main__": main()
