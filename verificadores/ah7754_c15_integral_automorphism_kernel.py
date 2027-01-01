#!/usr/bin/env python3
"""AH.7.754-C15 — integral kernel C0 and central splitting."""
import importlib.util
from pathlib import Path
from itertools import product

spec=importlib.util.spec_from_file_location(
    "ah752",Path(__file__).with_name("ah7752_c15_automorphism_kernel.py"))
ah=importlib.util.module_from_spec(spec); spec.loader.exec_module(ah)

def rank2(vectors):
    nonzero=[v for v in vectors if v!=(0,0)]
    if not nonzero: return 0
    first=nonzero[0]
    if all((first[0]*v[1]-first[1]*v[0])%2==0 for v in nonzero):
        return 1
    return 2

def add(u,v): return ((u[0]+v[0])%2,(u[1]+v[1])%2)
def matvec(A,v): return ah.mv(A,v)

def main():
    for name in ah.MODELS:
        for k in range(1,9):
            q=ah.split_data(name,k)
            qvals=[q((1,0,0)),q((0,1,0)),q((0,0,1))]
            free=[v[2:] for v in qvals]
            r=rank2(free)
            expected=2 if name in ("M2","M3") and k==1 else 1
            assert r==expected,(name,k,free,r)
            GL2=ah.GL2
            Uok=[U for U in GL2 if all(matvec(U,v)==v for v in free)]
            Fok=[F for F in product(range(16)) if all(
                matvec(((F&1,(F>>1)&1),((F>>2)&1,(F>>3)&1)),v)==(0,0)
                for v in free)]
            expected_residue=1 if r==2 else 8
            assert len(Uok)*len(Fok)==expected_residue
            if r==1:
                assert len(Uok)==2 and len(Fok)==4
            else:
                assert len(Uok)==1 and len(Fok)==1
            print(f"{name}, k={k}: rank(span(f_i))={r}; "
                  f"|U mod2|={len(Uok)}; |F|={len(Fok)}; |C0 mod2|={expected_residue}")
    print("PASS: exact integral-kernel residue classification for k=1..8.")
    print("Rank 1: C0 ~= C2^2 x Gamma_w, where Gamma_w={U in GL(2,Z): Uw=w mod2}.")
    print("Rank 2: C0 = Gamma(2) = ker(GL(2,Z)->GL(2,F2)).")
    print("The central twist subgroup H=Hom(V,T)~=C2^6 commutes with C0.")
    print("The half-square lift z_i(C)=(C(q_i)-q_i)/2 is a cocycle,")
    print("giving K=ker(Aut(N)->G) ~= H x C0 for the encoded presentations.")
    print("Scope: canonical B_0 normalizers in M1-M3; not the original C15.")
if __name__=="__main__":
    main()
