#!/usr/bin/env python3
"""AH.7.761-C15 — exact mod-2 residue quotient of the residual center kernel."""
import importlib.util
from pathlib import Path
from itertools import product

spec=importlib.util.spec_from_file_location(
    "ah754",Path(__file__).with_name("ah7754_c15_integral_automorphism_kernel.py"))
ah=importlib.util.module_from_spec(spec); spec.loader.exec_module(ah)

def rank2(vectors):
    nz=[v for v in vectors if v!=(0,0)]
    if not nz:return 0
    w=nz[0]
    return 1 if all((w[0]*v[1]-w[1]*v[0])%2==0 for v in nz) else 2

def main():
    GL2=ah.ah.GL2
    I=((1,0),(0,1))
    for name in ah.ah.MODELS:
        for k in range(1,9):
            q=ah.ah.split_data(name,k)
            qvals=[q((1,0,0)),q((0,1,0)),q((0,0,1))]
            W=[v[2:] for v in qvals]
            r=rank2(W)
            Us=[U for U in GL2 if all(ah.ah.mv(U,w)==w for w in W)]
            Fs=[]
            for bits in product(range(2),repeat=4):
                F=((bits[0],bits[1]),(bits[2],bits[3]))
                if all(ah.ah.mv(F,w)==(0,0) for w in W):Fs.append(F)
            image_size=len(Us)*len(Fs)
            if r==1:
                assert len(Us)==2 and len(Fs)==4 and image_size==8
                assert I in Us
                # Kernel of reduction is exactly Gamma(2), with F=0.
                assert sum(U==I for U in Us)==1
                label="C2^3"
            else:
                assert len(Us)==1 and Us[0]==I and len(Fs)==1
                assert Fs[0]==((0,0),(0,0)) and image_size==1
                label="trivial"
            print(f"{name}, k={k}: dim(W)={r}; |im(C0 mod 2)|={image_size}; "
                  f"residue={label}")
    print("PASS: exact residue images for all encoded models and k=1..8.")
    print("Rank 1: C0/Gamma(2) ~= C2^3; reduction kernel is Gamma(2).")
    print("Rank 2: C0=Gamma(2); residue image is trivial.")
    print("This finite residue quotient does not classify the integral extension E/H.")
if __name__=="__main__": main()
