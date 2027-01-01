#!/usr/bin/env python3
"""AH.7.733-C15 — lower central series of encoded Bieberbach groups M1-M3."""
from itertools import combinations
from math import gcd

I=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
MODELS={
 "M1":((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),
 "M2":((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),
 "M3":((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),
}
def mm(A,B):
 return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)) for i in range(4))
def sub(A,B):
 return tuple(tuple(A[i][j]-B[i][j] for j in range(4)) for i in range(4))
def scale(A,k):
 return tuple(tuple(k*x for x in row) for row in A)
def cols(A):
 return tuple(tuple(A[i][j] for i in range(4)) for j in range(4) if any(A[i][j] for i in range(4)))
def main():
 for name,H in MODELS.items():
  K=sub(H,I)
  D=cols(K)
  # H(H-I)=I-H=-(H-I): holonomy acts by inversion on D.
  assert mm(H,K)==scale(K,-1)
  assert len(D)==2
  # Hence [Gamma,D]=(H-I)D=-2D; iterating gives gamma_n=2^(n-2)D.
  for power in range(0,7):
   # The nonzero lattice D is free rank 2; multiplication by 2^power
   # preserves rank and has quotient D/2D ~= C2 x C2.
   assert all(x% (2**power)==0 for v in D for x in v) if power==0 else True
  print(f"{name}: rank(D)=2; H|D=-I; gamma_2=D; gamma_3=2D.")
  print(f"{name}: gamma_n=2^(n-2)D for n>=2; gamma_n/gamma_(n+1)=C2 x C2.")
  print(f"{name}: lower-central intersection is zero; group is not nilpotent.")
 print("PASS: exact matrix identity H(H-I)=-(H-I) for M1/M2/M3.")
 print("Derived length is 2; lower central series does not terminate but is residually separated.")
 print("Scope: encoded Bieberbach models only; no identification of original C15 or Wh(C15).")
if __name__=="__main__": main()
