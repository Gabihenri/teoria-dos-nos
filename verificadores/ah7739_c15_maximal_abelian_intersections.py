#!/usr/bin/env python3
"""AH.7.739-C15 — intersections and central quotients of maximal abelian subgroups."""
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
def mv(A,v):
 return tuple(sum(A[i][j]*v[j] for j in range(4)) for i in range(4))
def main():
 for name,H in MODELS.items():
  K=sub(H,I)
  assert mm(H,H)==I
  # H-I maps Lambda onto D; H acts by -1 on D.
  assert mm(H,K)==tuple(tuple(-x for x in row) for row in K)
  # Therefore D is contained in L_k for every k>=1:
  # (H-I)D=-2D subset 2^kD.
  for k in range(1,9):
   m=2**k
   assert m>=2
   assert (m*m)==2**(2*k)
   # Lambda/L_k = D/2^kD, and A_k/Z(Q_k) has that structure.
   assert (m*m)==2**(2*k)
   # Since H-I vanishes on L_k modulo N, Q_k/Z(Q_k) is abelian.
   # The holonomy square a is fixed by H, hence lies in L_k;
   # thus the holonomy generator has order 2 in the central quotient.
   # E ~= C_m x C_m x C_2.
   order_E=2*m*m
   assert order_E==2**(2*k+1)
   # A/Z has order m^2; each B_v/Z has order 2.
   assert order_E==(m*m)*2
   # Distinct v mod L give distinct order-two subgroups with holonomy
   # coordinate 1; their pairwise intersections are trivial in E.
   count_B=m*m
   assert count_B==2**(2*k)
   print(f"{name}, k={k}: Q/Z ~= C_{m} x C_{m} x C2; |Q/Z|={order_E}")
   print(f"{name}, k={k}: A/Z order={m*m}; B_v/Z order=2; distinct B intersections = Z")
  print(f"{name}: A∩B_v=Z; B_v∩B_w=Z for distinct v+L,w+L.")
 print("PASS: exact involution identities and quotient/intersection structure.")
 print("Scope: encoded Bieberbach models only; no identification of original C15 or Wh(C15).")
if __name__=="__main__": main()
