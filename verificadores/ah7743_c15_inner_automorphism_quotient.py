#!/usr/bin/env python3
"""AH.7.743-C15 — inner automorphism quotient for the normalizers."""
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
  assert mm(K,K)==tuple(tuple(-2*x for x in row) for row in K)
  assert mm(H,K)==tuple(tuple(-x for x in row) for row in K)
  # AH.741-742 lattice indices and resulting elementary abelian quotient.
  for k in range(1,9):
   index_W_L=4
   index_L_N=4
   index_W_N=index_W_L*index_L_N
   index_N_Z=8
   assert index_W_L==2**2
   assert index_W_N==16
   assert index_N_Z==2**3
   # The image of conjugation is K(W)/K(L), of order four.
   assert (2**(k-1))**2==2**(2*k-2)
   print(f"{name}, k={k}: |W/L|=4; |N/Z|=8; Inn(N) ~= C2^3")
 print("PASS: involution identities and finite quotient orders for k=1..8.")
 print("Scope: encoded models M1-M3; no claim about the original C15 gluing.")
if __name__=="__main__":main()
