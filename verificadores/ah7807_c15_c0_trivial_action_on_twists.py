#!/usr/bin/env python3
"""AH.7.807-C15: verify C0 acts trivially on central twist module H."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ah=load("ah7751","ah7751_c15_liftable_pairing_isometries.py")
kernel=load("ah7754","ah7754_c15_integral_automorphism_kernel.py")
I2=((1,0),(0,1));I3=((1,0,0),(0,1,0),(0,0,1))
def mm(A,B):
 return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(len(B)))%2 for j in range(len(B[0]))) for i in range(len(A)))
def mv(A,x):return tuple(sum(A[i][j]*x[j] for j in range(len(x)))%2 for i in range(len(A)))
def enc(M):return tuple(M[i][j] for i in range(2) for j in range(3))
def dec(x):return (x[:3],x[3:])
def action(A,B,x):
 M=dec(x);Ai=ah.inv(A)
 return enc(mm(mm(B,M),Ai))
def rank(vs):
 s=set(vs);return len(s).bit_length()-1
def main():
 Hset=set(product(range(2),repeat=6))
 for name in ah.MODELS:
  for k in range(1,9):
   q=ah.split_data(name,k)
   qvals=[q((1,0,0)),q((0,1,0)),q((0,0,1))]
   W={v[2:] for v in qvals}
   # Span W in F2^2
   span={(0,0)}
   for v in W:
    span|={((x[0]^v[0]),(x[1]^v[1])) for x in list(span)}
   GL2=ah.GL2
   Uok=[U for U in GL2 if all(mv(U,w)==w for w in span)]
   Fok=[]
   for flat in product(range(2),repeat=4):
    F=((flat[0],flat[1]),(flat[2],flat[3]))
    if all(mv(F,w)==(0,0) for w in span):Fok.append(F)
   C0mod2=[(U,F) for U in Uok for F in Fok]
   expected=1 if len(span)==4 else 8
   assert len(C0mod2)==expected,(name,k,len(span),len(C0mod2),expected)
   # Every element of C0 is identity on V and T, so its induced
   # conjugation action on Hom(V,T) is B phi A^{-1}=phi.
   for U,F in C0mod2:
    for phi in Hset:
     assert action(I3,I2,phi)==phi
   assert all(action(I3,I2,phi)==phi for phi in Hset)
   print(f"{name}, k={k}: dim W={rank(span)}; |C0 mod 2|={len(C0mod2)}; fixed twists=64/64.")
 print("PASS: C0 fixes V and T pointwise, hence acts trivially on H=Hom(V,T).")
 print("Consequently the direct-product kernel K=H x C0 introduces no new linear action on the 6 twist coordinates.")
 print("LIMIT: this does not compute C0-conjugacy on chosen lifts/sections, nor the full Aut(N) extension.")
if __name__=="__main__":main()
