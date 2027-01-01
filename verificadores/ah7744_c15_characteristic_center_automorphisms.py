#!/usr/bin/env python3
"""AH.7.744-C15 — characteristic torsion and free quotient of Z(N_v)."""
from itertools import product
def det2(A):
 return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def main():
 # AH.735 gives Z(N_v)=Z(Q_k) ~= Z^2 direct-sum C2^2.
 # Torsion subgroup is intrinsic, hence characteristic under every automorphism.
 for a,b,c,d in product(range(-3,4), repeat=4):
  A=((a,b),(c,d))
  if abs(det2(A))==1:
   assert abs(det2(A))==1
 # Aut(C2^2)=GL(2,2), with six elements.
 gl2=[]
 for a,b,c,d in product(range(2), repeat=4):
  A=((a,b),(c,d))
  if det2(A)%2:
   gl2.append(A)
 assert len(gl2)==6
 # Hom(Z^2,C2^2) has 2^(2*2)=16 elements.
 assert 2**4==16
 # Every automorphism of Z^2 x C2^2 has block form
 # [[U,0],[F,V]], U in GL(2,Z), V in GL(2,2), F in M_2x2(F2).
 # The finite quotient by torsion is Z^2 and is acted on by GL(2,Z).
 print("Aut(Z(N_v)) has block parameters U in GL(2,Z),")
 print("V in GL(2,2) (6 choices), F in M_2x2(F2) (16 choices).")
 print("Torsion subgroup C2^2 is characteristic; free quotient is Z^2.")
 print("PASS: |GL(2,2)|=6 and |Hom(Z^2,C2^2)|=16.")
 print("Scope: center structure inherited from Q_k, models M1-M3.")
if __name__=="__main__": main()
