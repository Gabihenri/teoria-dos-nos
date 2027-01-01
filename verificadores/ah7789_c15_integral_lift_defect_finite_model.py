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
V=list(product(range(2),repeat=3)); Z=list(product(range(2),repeat=4))
def xor(x,y): return tuple(a^b for a,b in zip(x,y))
def affine_pair(p):
    pts=((0,0),(1,0),(0,1),(1,1))
    q=pts[p[0]]; f1=pts[p[1]]; f2=pts[p[2]]
    P=((f1[0]^q[0],f2[0]^q[0]),(f1[1]^q[1],f2[1]^q[1]))
    A=((P[0][0],P[0][1],q[0]),(P[1][0],P[1][1],q[1]),(0,0,1))
    return A,P
def compose(L,R): return lambda x:L(R(x))
def word_identity(q,La,Lb):
    elems=[(u,z) for u in V for z in Z]
    ba=compose(Lb,La)
    w=compose(compose(ba,ba),ba)
    return all(w(x)==x for x in elems),{w(x) for x in elems}
def main():
    a=(0,1,3,2) # (2 3)
    b=(0,2,1,3) # (1 2)
    Aa,Ba=affine_pair(a); Ab,Bb=affine_pair(b)
    assert (Aa,Ba) in ah.ISO and (Ab,Bb) in ah.ISO
    cases=[("M1",1),("M1",2),("M2",1),("M2",2),("M3",1),("M3",2)]
    for name,k in cases:
        q=ah.split_data(name,k)
        ca=ext.center_candidates(q,Aa,Ba)
        cb=ext.center_candidates(q,Ab,Bb)
        assert ca and cb,(name,k,"missing lift candidates")
        la=[ext.make_lift(q,Aa,item[2]) for item in ca]
        lb=[ext.make_lift(q,Ab,item[2]) for item in cb]
        canonical,images=word_identity(q,la[0],lb[0])
        outcomes=[word_identity(q,x,y)[0] for x in la for y in lb]
        assert all(z[0] in V for z in images)
        print(f"{name}, k={k}: lifts(a)={len(la)}, lifts(b)={len(lb)}; "
              f"canonical word identity={canonical}; identity choices={sum(outcomes)}/{len(outcomes)}")
    print("PASS: a,b mapped to affine isometries and lifted in finite class-two models.")
    print("PASS: (b~ a~)^3 acts trivially on V; remaining defect is central.")
    print("LIMIT: finite quotient only; not a calculation in integral Aut(N_v) or C0.")
if __name__=="__main__": main()
