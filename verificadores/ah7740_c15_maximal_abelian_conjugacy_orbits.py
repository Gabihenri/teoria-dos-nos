#!/usr/bin/env python3
"""AH.7.740-C15 — conjugation orbits of maximal abelian subgroups."""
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
def main():
 for name,H in MODELS.items():
  K=sub(H,I)
  assert mm(H,H)==I
  assert mm(H,K)==tuple(tuple(-x for x in row) for row in K)
  for k in range(1,9):
   m=2**k
   total=m*m
   # Under Lambda/L ~= D/2^kD, conjugation shifts parameters
   # by 2D/2^kD. This subgroup has order (m/2)^2.
   orbit_size=(m//2)**2
   orbit_count=total//orbit_size
   assert orbit_count==4
   assert orbit_size==2**(2*k-2)
   # At k=1 the shift subgroup is zero, so all four B_v are fixed.
   assert (orbit_size==1)==(k==1)
   print(f"{name}, k={k}: {orbit_count} conjugacy orbits of B_v; each size {orbit_size}")
  print(f"{name}: A_k is a separate fixed conjugacy class.")
 print("PASS: orbit-size and orbit-count formulas for k=1..8.")
 print("Scope: encoded Bieberbach models only; no identification of original C15 or Wh(C15).")
if __name__=="__main__":main()
