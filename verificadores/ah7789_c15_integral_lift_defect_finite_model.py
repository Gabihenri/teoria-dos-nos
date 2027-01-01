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
def generators():
    out=[]
    for i in range(3):
        u=tuple(int(j==i) for j in range(3)); out.append((u,(0,0,0,0)))
    for i in range(4):
        z=tuple(int(j==i) for j in range(4)); out.append(((0,0,0),z))
    return out
GEN=generators()
def map_power_identity(L,n):
    power=L
    for _ in range(n-1): power=compose(L,power)
    return all(power(x)==x for x in GEN)
def word_identity(La,Lb):
    ba=compose(Lb,La); w=compose(compose(ba,ba),ba)
    images=[w(x) for x in GEN]
    return all(y==x for x,y in zip(GEN,images)),images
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
        c0_identity=c0_local=c0_both=0
        for x in la:
            for y in lb:
                ia=map_power_identity(x,2); ib=map_power_identity(y,2)
                iw=word_identity(x,y)[0]
                c0_local+=int(ia and ib)
                c0_identity+=int(iw)
                c0_both+=int(ia and ib and iw)
        ha=[twist(la[0],phi) for phi in phis]
        hb=[twist(lb[0],phi) for phi in phis]
        h_identity=h_local=h_both=0
        for x in ha:
            for y in hb:
                ia=map_power_identity(x,2); ib=map_power_identity(y,2)
                iw=word_identity(x,y)[0]
                h_local+=int(ia and ib)
                h_identity+=int(iw)
                h_both+=int(ia and ib and iw)
        canonical,images=word_identity(la[0],lb[0])
        assert all(z[0] in V for z in images)
        print(f"{name}, k={k}: C0 mod-2 residues: w=1 {c0_identity}/64; a²=b²=1 {c0_local}/64; "
              f"both {c0_both}/64.")
        print(f"  H twists on canonical C0 lifts: w=1 {h_identity}/4096; "
              f"a²=b²=1 {h_local}/4096; both {h_both}/4096.")
    print("PASS: a,b mapped to AGL(2,F2) and lifted in finite class-two models.")
    print("PASS: compatible mod-2 center maps and all 64x64 H twists tested.")
    print("LIMIT: finite quotient only; not integral Aut(N_v) or full C0.")
if __name__=="__main__": main()
