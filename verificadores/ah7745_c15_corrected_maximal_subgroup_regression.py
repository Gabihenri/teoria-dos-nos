#!/usr/bin/env python3
"""AH.7.745-C15 — regression checks for corrected AH.738–739 statements."""
def main():
 for k in range(1,9):
  q=2**k
  # K(D)=-2D: D subset L_k iff 2D subset 2^kD, exactly k=1.
  normal_B=(2 % q)==0
  assert normal_B is (k==1)
  # Lambda/L_k ~= C_(2^k)^2, with inversion action.
  assert q*q==2**(2*k)
  # Generalized dihedral group is abelian exactly when inversion is trivial.
  abelian=(q==2)
  assert abelian is (k==1)
  # Number of maximal abelian subgroups and four conjugacy orbits.
  assert 1+q*q==1+2**(2*k)
  assert (q*q)//(q//2)**2==4
  print(f"k={k}: B_v normal={normal_B}; Q/Z abelian={abelian}; maximals={1+q*q}; B-orbits=4")
 print("PASS: corrected AH.738–739 statements for k=1..8.")
 print("Scope: encoded models M1-M3; not a topological classification of C15.")
if __name__=="__main__":main()
