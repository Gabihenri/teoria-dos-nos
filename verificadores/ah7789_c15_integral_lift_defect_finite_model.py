#!/usr/bin/env python3
"""AH.7.789-C15: finite lift defect and C0/H change-of-lift audit."""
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
    P=((f1[0]^q[0],f2[0]^q[0]),(f1[1]^q[1],f2[1]^q[1]))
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
    ba=compose(Lb,La); w=compose(compose(ba,ba),ba)
    images=[w(x) for x in generators]
    return all(y==x for x,y in zip(generators,images)),images
def main():
    a=(0,1,3,2) # (2 3)
    b=(0,2,1,3) # (1 2)
    Aa,Ba=affine_pair(a); Ab,Bb=affine_pair(b)
    assert (Aa,Ba) in ah.ISO and (Ab,Bb) in ah.ISO
    cases=[("M1",1),("M1",2),("M2",2),("M3",2)]
    phis=[tuple(tuple(bits[2*i+j] for j in range(3)) for i in range(2))
          for bits in product(range(2),repeat=6)]
    for name,k in cases:
        q=ah.split_data(name,k)
        ca=ext.center_candidates(q,Aa,Ba); cb=ext.center_candidates(q,Ab,Bb)
        assert ca and cb,(name,k,"missing lift candidates")
        la=[ext.make_lift(q,Aa,item[2]) for item in ca]
        lb=[ext.make_lift(q,Ab,item[2]) for item in cb]
        # Enumerate all finite center-map choices (the mod-2 C0 data).
        c0_identity=0; c0_total=0
        for x in la:
            for y in lb:
                if word_identity(x,y)[0]: c0_identity+=1
                c0_total+=1
        # For one fixed center-map pair, enumerate all central twists Hom(V,T).
        ha=[twist(la[0],phi) for phi in phis]
        hb=[twist(lb[0],phi) for phi in phis]
        h_identity=0
        for x in ha:
            for y in hb:
                if word_identity(x,y)[0]: h_identity+=1
        canonical,images=word_identity(la[0],lb[0])
        assert all(z[0] in V for z in images)
        print(f"{name}, k={k}: C0-residue choices {c0_identity}/{c0_total} make w identity; "
              f"canonical={canonical}; H-twist choices {h_identity}/{len(ha)*len(hb)}")
    print("PASS: a,b mapped to AGL(2,F2) isometries and lifted in finite class-two models.")
    print("PASS: all compatible mod-2 center maps C0 and all 64x64 H twists")
    print("were tested in the stated representative cases.")
    print("LIMIT: finite quotient only; not a calculation in integral Aut(N_v) or full C0.")
if __name__=="__main__": main()
