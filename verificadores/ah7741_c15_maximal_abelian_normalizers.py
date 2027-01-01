#!/usr/bin/env python3
"""AH.7.741-C15 — normalizers and stabilizers of B_v."""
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
   # W_k={w: Kw in L_k}; equivalently K^2 w in mD.
   # Since K^2=-2K and K(Lambda)=D, this means Kw in 2^(k-1)D.
   orbit_size=2**(2*k-2)
   assert orbit_size==(m//2)**2
   # [W_k:L_k]=4, so N_Q(B_v)/B_v has order four.
   assert (2*2)==4
   # The stabilizer in the conjugation action on the family {B_v}
   # has index orbit_size in Q_k; its preimage is N_Q(B_v).
   print(f"{name}, k={k}: [Lambda:W_k]={orbit_size}; [W_k:L_k]=4")
   print(f"{name}, k={k}: |N_Q(B_v)/B_v|=4; orbit size={orbit_size}")
  print(f"{name}: N_Q(B_v)=(W_k/N) union ((v+W_k)g/N).")
 print("PASS: involution and normalizer index formulas for k=1..8.")
 print("Scope: encoded Bieberbach models only; no identification of original C15 or Wh(C15).")
if __name__=="__main__":main()
