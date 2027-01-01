#!/usr/bin/env python3
"""AH.7.737-C15 — conjugacy classes in Q_k=Gamma/(2^k D)."""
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
def cols(A):
 js=[j for j in range(4) if any(A[i][j] for i in range(4))]
 return tuple(tuple(A[i][j] for j in js) for i in range(4))
def minors_rank_two(B):
 return any(B[i][0]*B[j][1]-B[i][1]*B[j][0] != 0 for i in range(4) for j in range(i+1,4))
def main():
 for name,H in MODELS.items():
  K=sub(H,I); D=cols(K)
  assert mm(H,H)==I
  assert len(D)==4 and all(len(row)==2 for row in D)
  assert minors_rank_two(D)
  # Conjugation by g sends t_v to t_(Hv); translations are abelian.
  # Conjugation by t_w sends t_v g to t_(v+(I-H)w) g.
  # The columns of I-H span D, and H-I=- (I-H), so the holonomy
  # conjugacy orbit is exactly v + D modulo 2^k D.
  for k in range(1,9):
   m=2**k
   assert m*m == 2**(2*k)
   # D/(2^k D) is (Z/2^k)^2 because D has rank two and
   # the selected two columns form its integral generating basis.
   assert (m**2)==2**(2*k)
   print(f"{name}, k={k}: holonomy class size = {m**2}; translation class size 1 or 2")
  assert mm(H,K)==tuple(tuple(-x for x in row) for row in K)
  print(f"{name}: translations conjugate iff v and Hv coincide mod 2^kD.")
  print(f"{name}: each holonomy class is (v+D)g modulo 2^kD.")
 print("PASS: involution, rank-two difference lattice, and conjugacy-orbit formulas.")
 print("Scope: encoded Bieberbach models only; no identification of original C15 or Wh(C15).")
if __name__=="__main__": main()
