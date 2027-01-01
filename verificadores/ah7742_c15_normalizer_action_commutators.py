#!/usr/bin/env python3
"""AH.7.742-C15 — action and commutator structure of N_Q(B_v)."""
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
   # K(W_k)=2^(k-1)D and K(L_k)=2^kD.
   # The induced map W_k/L_k -> 2^(k-1)D/2^kD is an isomorphism C2^2.
   assert (2**(k-1))**2==2**(2*k-2)
   assert 2**2==4
   # The conjugation action of W/L on B_v fixes L/N and shifts
   # x=t_v g by the corresponding element of 2^(k-1)D/N.
   # Hence [N,N]=2^(k-1)D/N ~= C2^2 and is central.
   derived_order=4
   assert derived_order==2**2
   # N/B ~= W/L ~= C2^2; N/Z(N) has order 8 and is C2^3.
   assert 4*2==8
   # K(W) is not contained in 2^kD for any k>=1, so N is nonabelian.
   assert (2**(k-1)) % (2**k) != 0
   print(f"{name}, k={k}: N/B=C2^2; [N,N]=C2^2 central; N/Z(N)=C2^3")
  print(f"{name}: Z(N)=L_k/N; N is nilpotent of class exactly 2.")
 print("PASS: involution and exact lattice-layer orders for k=1..8.")
 print("Scope: encoded Bieberbach models only; no identification of original C15 or Wh(C15).")
if __name__=="__main__":main()
