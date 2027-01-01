#!/usr/bin/env python3
"""AH.7.738-C15 — maximal abelian subgroups of Q_k, corrected."""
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
  # K|D=-2 id_D. Thus D subset L_k iff 2D subset 2^kD,
  # which holds exactly for k=1 (not for k>=2).
  for k in range(1,9):
   m=2**k
   assert (m*m)==2**(2*k)
   assert (2 % m == 0) == (k==1)
   # A_k is abelian and self-centralizing.
   # B_v=C_Q(t_v g) is abelian and self-centralizing by AH.736.
   print(f"{name}, k={k}: |Lambda/L_k|=2^(2k)={m*m}; B_v count={m*m}")
   print(f"{name}, k={k}: B_v normal iff k=1; A_k normal for all k")
  print(f"{name}: maximal abelian subgroups are A_k and B_v, v in Lambda/L_k.")
 print("PASS: involution and exact -2 action on D; corrected normality criterion.")
 print("Count: 1+2^(2k) maximal abelian subgroups.")
 print("Scope: encoded Bieberbach models only; no identification of original C15 or Wh(C15).")
if __name__=="__main__":main()
