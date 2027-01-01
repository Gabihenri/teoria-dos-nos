#!/usr/bin/env python3
"""AH.7.798-C15: exact integral parametrization of individual D8 generator lifts."""
import importlib.util
from pathlib import Path
from itertools import product

def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
d8=load("ah796","ah7796_c15_d8_sections_h_conjugacy.py")
base=d8.base;ah=d8.ah;ext=d8.ext
I2=((1,0),(0,1))
taus=list(product(range(2),repeat=6))
def main():
 for name in ("M2","M3"):
  k=1;qs,_,_=d8.data_basis(name,k);qmod=ah.split_data(name,k)
  G=set(ah.liftable(name,k));pair=None
  for r,s in product(G,repeat=2):
   if d8.order(r)==4 and d8.order(s)==2 and d8.mul(d8.mul(s,r),s)==d8.power(r,3):
    pair=(r,s);break
  assert pair is not None
  for label,g,n in (("r",pair[0],4),("s",pair[1],2)):
   A,B=g;cands=ext.center_candidates(qmod,A,B)
   assert len(cands)==1,(name,label,"expected unique mod-2 center map",len(cands))
   Uraw,Fraw,_=cands[0]
   B2,U2,F=d8.transform_center_candidate(name,k,B,Uraw,Fraw)
   # Every integral lift of this fixed mod-2 center map is obtained
   # by U in the full congruence coset U == U2 (mod 2), together
   # with one of 64 central twists tau. The coset need not be Gamma(2).
   tested=0
   for a,b,c,d in product(range(-2,3),repeat=4):
    U=((a,b),(c,d))
    if abs(a*d-b*c)!=1:continue
    if tuple(tuple(x%2 for x in row) for row in U)!=U2:continue
    for tau in taus:
     L=base.exact_lift(qs,A,B2,U,F,tau)
     assert not base.identity(L)
     tested+=1
   assert tested>0
   print(f"{name}: generator {label}, quotient order {n}; unique mod-2 center datum (B={B2}, U2={U2}, F={F}); tested {tested} exact integral lifts.")
  print(f"{name}: individual lifts lie in the congruence cosets U mod 2 = U2(r), U2(s), with tau in F2^6; section relations couple the two choices.")
 print("PASS: unique residual center data and exact-lift construction verified for both D8 generators.")
 print("LIMIT: no classification of pairs satisfying R^4=S^2=(SR)^2=1; no claim that bounded search is complete.")
if __name__=="__main__":main()
