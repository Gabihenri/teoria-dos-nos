#!/usr/bin/env python3
"""AH.7.814-C15: intersect integral pair-centralizers with Gamma(2)."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
prev=load("ah813","ah7813_c15_integral_centralizers_reflection_classes.py")
d8=prev.d8;base=prev.base;ah=prev.ah;ext=prev.ext
I=((1,0),(0,1))
def mod2(A):return tuple(tuple(x%2 for x in row) for row in A)
def main():
 for name in ("M2","M3"):
  k=1;qs,_,_=d8.data_basis(name,k);qmod=ah.split_data(name,k);G=set(ah.liftable(name,k))
  r,s=next((r,s) for r,s in product(G,repeat=2)
   if d8.order(r)==4 and d8.order(s)==2 and d8.mul(d8.mul(s,r),s)==d8.power(r,3))
  def lifts(g,n):
   A,B=g;out=[]
   for U,F,_ in ext.center_candidates(qmod,A,B):
    B2,U2,F2=d8.transform_center_candidate(name,k,B,U,F)
    for Uint in d8.integral_lifts(U2):
     for tau in product(range(2),repeat=6):
      L=base.exact_lift(qs,A,B2,Uint,F2,tau)
      if base.identity(base.power(L,n)):out.append(L)
   return out
  R=lifts(r,4);S=lifts(s,2)
  sections=[(x,y) for x in R for y in S if base.identity(base.compose(base.compose(base.compose(y,x),y),x))]
  assert len(sections)==1024
  hist={}
  for x,y in sections:
   A=prev.prev.prev.prev.center_free_matrix(x);B=prev.prev.prev.prev.center_free_matrix(y)
   sig=prev.prev.sig(A,B);dim=4-prev.prev.rank_q(prev.prev.comm_eq_rows(A,B))
   if dim==2:
    assert B==A or B==tuple(tuple(-x for x in row) for row in A)
    in_gamma2=(mod2(A)==I)
    # C_GL2Z={±I,±A}; intersect with Gamma(2).
    stab=4 if in_gamma2 else 2
    hist.setdefault((sig,in_gamma2,stab),0);hist[(sig,in_gamma2,stab)]+=1
   else:
    assert dim==1
    hist.setdefault((sig,False,2),0);hist[(sig,False,2)]+=1
  print(f"{name}, k=1: centralizer intersection with Gamma(2):")
  for key,count in sorted(hist.items()):print(f"  count={count}; signature={key[0]}; A in Gamma(2)={key[1]}; stabilizer order={key[2]}")
 print("PASS: exact intersection C_GL2Z(Ur,Us) ∩ Gamma(2) computed for all 2048 sections.")
 print("LIMIT: this is the stabilizer of the matrix pair under simultaneous conjugation by Gamma(2), not the stabilizer of the full D8 section under all automorphisms.")
if __name__=="__main__":main()
