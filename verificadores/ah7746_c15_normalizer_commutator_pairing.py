#!/usr/bin/env python3
"""AH.7.746-C15 — commutator pairing of the normalizer quotient."""
from itertools import product
V=list(product(range(2), repeat=3))
def beta(u,v):
 return ((u[0]*v[2]+u[2]*v[0])%2,
         (u[1]*v[2]+u[2]*v[1])%2)
def main():
 zero=(0,0)
 # Bilinearity and alternation on V=F_2^3.
 for u,v,w in product(V, repeat=3):
  assert beta(u,u)==zero
  assert beta(u,v)==beta(v,u)
  assert beta((u[0]^v[0],u[1]^v[1],u[2]^v[2]),w)==tuple(
   (beta(u,w)[i]^beta(v,w)[i]) for i in range(2))
 # The radical is trivial: pairing with e3 detects first two coordinates;
 # pairing with e1 detects the third coordinate.
 radical=[u for u in V if all(beta(u,v)==zero for v in V)]
 assert radical==[(0,0,0)]
 image={beta(u,v) for u,v in product(V,repeat=2)}
 assert image=={(0,0),(1,0),(0,1),(1,1)}
 assert len(image)==4
 print("V=N/Z ~= F_2^3; T=[N,N] ~= F_2^2.")
 print("beta(e1,e3)=c1, beta(e2,e3)=c2; all other basis pairings vanish.")
 print("beta is alternating, bilinear, surjective, and has zero radical.")
 print("PASS: commutator pairing structure.")
 print("Square/lift data are not determined by beta; full Aut(N) remains open.")
if __name__=="__main__":main()
