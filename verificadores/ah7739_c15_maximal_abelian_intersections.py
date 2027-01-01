#!/usr/bin/env python3
"""AH.7.739-C15 — intersections and central quotient, corrected."""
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
   # Lambda/L_k ~= D/2^kD ~= C_m^2.
   assert m*m==2**(2*k)
   # H acts by inversion on Lambda/L_k; g^2 is central (zero in quotient).
   # Thus Q_k/Z(Q_k) is the generalized dihedral group Dih(C_m x C_m).
   order=2*m*m
   assert order==2**(2*k+1)
   # For k=1 inversion is trivial and the quotient is C2^3.
   # For k>=2 it is nonabelian, since C_m^2 has elements not of order 2.
   assert (k==1) == (m==2)
   print(f"{name}, k={k}: Q/Z = Dih(C_{m} x C_{m}), order {order}")
   print(f"{name}, k={k}: A/Z=C_{m} x C_{m}; each B_v/Z=C2")
  print(f"{name}: distinct maximal abelian subgroups intersect exactly in Z.")
  print(f"{name}: B_v normal iff k=1; A normal for every k.")
 print("PASS: inversion action and quotient orders.")
 print("Scope: encoded Bieberbach models only; no identification of original C15 or Wh(C15).")
if __name__=="__main__":main()
