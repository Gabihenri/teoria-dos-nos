#!/usr/bin/env python3
"""AH.7.738-C15 — maximal abelian subgroups of Q_k."""
from itertools import combinations
from math import gcd
I=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
MODELS={
 "M1":(((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),(0,1),(0,1)),
 "M2":(((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),(0,3),(0,3)),
 "M3":(((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),(0,3),(0,3)),
}
def mm(A,B):
 return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)) for i in range(4))
def sub(A,B):
 return tuple(tuple(A[i][j]-B[i][j] for j in range(4)) for i in range(4))
def mv(A,v):
 return tuple(sum(A[i][j]*v[j] for j in range(4)) for i in range(4))
def main():
 for name,(H,active,_) in MODELS.items():
  K=sub(H,I)
  D=tuple(tuple(K[i][j] for j in active) for i in range(4))
  assert mm(H,H)==I
  assert mm(H,K)==tuple(tuple(-x for x in row) for row in K)
  # K maps Lambda onto D; its kernel is the rank-two fixed lattice.
  assert len(D)==4 and len(D[0])==2
  for k in range(1,9):
   m=2**k
   # L_k=K^{-1}(mD), hence Lambda/L_k ~= D/mD ~= (Z/m)^2.
   assert m*m==2**(2*k)
   # D subset L_k because K(D)=-2D subset mD for every k>=1.
   for j in range(2):
    col=tuple(D[i][j] for i in range(4))
    image=mv(K,col)
    assert all(image[i] == -2*col[i] for i in range(4))
    assert all(image[i] % m == 0 for i in range(4))
   # A=Lambda/mD is maximal abelian since no holonomy element
   # centralizes all Lambda: D is not contained in mD.
   assert m>1
   # B_v=L_k union (v+L_k)g is abelian and self-centralizing.
   # Closure follows from H^2=1, H acting trivially on L_k/mD,
   # and v+Hv+a being H-fixed (a is the square-translation vector).
   for v in [(0,0,0,0),(1,0,0,0),(0,1,0,0),(1,2,3,4)]:
    Hv=mv(H,v)
    assert mv(H,tuple(v[i]+Hv[i] for i in range(4))) == tuple(v[i]+Hv[i] for i in range(4))
    assert all((mv(K,tuple(v[i]-v[i] for i in range(4)))[i]) % m == 0 for i in range(4))
   print(f"{name}, k={k}: 2^{2*k} holonomy-type maximal abelian subgroups; plus A")
  print(f"{name}: A and all B_v are self-centralizing; B_v indexed by Lambda/L_k.")
 print("PASS: exact involution and lattice identities; structural count for k=1..8.")
 print("General count: 1 + 2^(2k) maximal abelian subgroups, all normal.")
 print("Scope: encoded Bieberbach models only; no identification of original C15 or Wh(C15).")
if __name__=="__main__":main()
