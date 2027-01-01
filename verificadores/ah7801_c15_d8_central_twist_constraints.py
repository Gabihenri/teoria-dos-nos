#!/usr/bin/env python3
"""AH.7.801-C15: finite central-block/twist constraints for fixed free lifts."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
d8=load("ah796","ah7796_c15_d8_sections_h_conjugacy.py")
base=d8.base;ah=d8.ah;ext=d8.ext
T=((1,0),(1,1));TAUS=list(product(range(2),repeat=6))
def compose(f,g):return base.compose(f,g)
def key(f):return tuple(f(x) for x in base.GEN)
def get_pair(name,k):
 G=set(ah.liftable(name,k))
 for r,s in product(G,repeat=2):
  if d8.order(r)==4 and d8.order(s)==2 and d8.mul(d8.mul(s,r),s)==d8.power(r,3):return r,s
 raise AssertionError("D8 quotient generators missing")
def make_family(name,k,g,U):
 qs,_,_=d8.data_basis(name,k);qmod=ah.split_data(name,k);A,B=g
 out=[]
 for Ur,Fraw,_ in ext.center_candidates(qmod,A,B):
  B2,U2,F=d8.transform_center_candidate(name,k,B,Ur,Fraw)
  assert U2==T
  for tau in TAUS:
   L=base.exact_lift(qs,A,B2,U,F,tau)
   out.append((tau,L))
 assert len(out)==64
 return out
def main():
 for name in ("M2","M3"):
  k=1;r,s=get_pair(name,k)
  R=make_family(name,k,r,T);S=make_family(name,k,s,T)
  valid=[]
  for tr,Ri in R:
   for ts,Si in S:
    if base.identity(compose(compose(compose(Si,Ri),Si),Ri)):
     valid.append((tr,ts))
  assert valid,(name,"no central twists solve relation")
  # The valid set is a subset of F2^12. Check whether it is an affine
  # subspace by translating by one solution and testing closure/additivity.
  zero=valid[0]
  def xor(a,b):return tuple(x^y for x,y in zip(a,b))
  def flatten(pair):return pair[0]+pair[1]
  V={xor(flatten(p),flatten(zero)) for p in valid}
  assert (0,)*12 in V
  linear=all(xor(a,b) in V for a in V for b in V)
  if linear:
   basis=[]
   span={(0,)*12}
   for v in sorted(V):
    if v not in span:
     basis.append(v);span={xor(x,y) for x in span for y in (0,)+tuple()} if False else span
     old=list(span);span.update(xor(x,v) for x in old)
   assert len(span)==len(V)
  print(f"{name}, k=1, U_r=U_s=T: valid twist pairs={len(valid)}/4096; affine-subspace={linear}; dimension={len(V).bit_length()-1 if linear else 'n/a'}.")
  if linear: print(f"  twist-difference span rank={len(basis)}; one base solution={zero}.")
 print("PASS: exact central twist constraints computed for fixed free blocks U_r=U_s=T.")
 print("LIMIT: this fixes one free-block pair; other involutions X and U_r remain to be classified.")
if __name__=="__main__":main()
