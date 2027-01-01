#!/usr/bin/env python3
"""AH.7.811-C15: classify real spectral types of free-center matrices."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
prev=load("ah810","ah7810_c15_joint_free_center_invariants.py")
d8=prev.d8;base=prev.base;ah=prev.ah;ext=prev.ext
def spectral_type(A):
 t=prev.prev.trace(A);d=prev.prev.det(A);disc=t*t-4*d
 if d==1:
  if disc<0:return "elliptic"
  if disc==0:
   return "scalar_parabolic" if A in (((1,0),(0,1)),((-1,0),(0,-1))) else "parabolic"
  return "hyperbolic"
 if d==-1:
  return "reflection" if t==0 else "hyperbolic_orientation_reversing"
 raise AssertionError((A,d))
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
  sections=[(x,y) for x in R for y in S
   if base.identity(base.compose(base.compose(base.compose(y,x),y),x))]
  assert len(sections)==1024
  pairs=[(prev.prev.center_free_matrix(x),prev.prev.center_free_matrix(y)) for x,y in sections]
  hist={}
  individual_r={};individual_s={}
  for A,B in pairs:
   tr=(spectral_type(A),spectral_type(B))
   hist[tr]=hist.get(tr,0)+1
   individual_r[spectral_type(A)]=individual_r.get(spectral_type(A),0)+1
   individual_s[spectral_type(B)]=individual_s.get(spectral_type(B),0)+1
   assert abs(prev.prev.det(A))==abs(prev.prev.det(B))==1
  print(f"{name}, k=1: paired spectral types={sorted(hist.items())}")
  print(f"  r types={sorted(individual_r.items())}; s types={sorted(individual_s.items())}")
 print("PASS: all 2048 enumerated pairs classified by exact determinant/discriminant.")
 print("LIMIT: spectral type is a coarse real-conjugacy invariant, not an integral simultaneous-conjugacy classification.")
if __name__=="__main__":main()
