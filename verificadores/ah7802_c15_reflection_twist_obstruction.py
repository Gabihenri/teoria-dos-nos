#!/usr/bin/env python3
"""AH.7.802-C15: test central twists over the explicit reflection from AH.800."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
d8=load("ah796","ah7796_c15_d8_sections_h_conjugacy.py")
base=d8.base;ah=d8.ah;ext=d8.ext
T=((1,0),(1,1));X=((3,2),(-4,-3));Ur=T;Us=((1,2),(-1,-3))
TAUS=list(product(range(2),repeat=6))
def compose(f,g):return base.compose(f,g)
def get_pair(name,k):
 G=set(ah.liftable(name,k))
 for r,s in product(G,repeat=2):
  if d8.order(r)==4 and d8.order(s)==2 and d8.mul(d8.mul(s,r),s)==d8.power(r,3):return r,s
 raise AssertionError("D8 quotient generators missing")
def make_family(name,k,g,U):
 qs,_,_=d8.data_basis(name,k);qmod=ah.split_data(name,k);A,B=g
 out=[]
 for Uraw,Fraw,_ in ext.center_candidates(qmod,A,B):
  B2,U2,F=d8.transform_center_candidate(name,k,B,Uraw,Fraw)
  assert U2==T
  assert tuple(tuple(v%2 for v in row) for row in U)==U2
  for tau in TAUS:
   out.append((tau,base.exact_lift(qs,A,B2,U,F,tau)))
 return out
def main():
 assert d8mod(X)==((1,0),(0,1)) and d8mm(Us,Ur)==X and d8mm(X,X)==((1,0),(0,1))
 for name in ("M2","M3"):
  k=1;r,s=get_pair(name,k)
  R=make_family(name,k,r,Ur);S=make_family(name,k,s,Us)
  valid=[]
  for tr,Ri in R:
   for ts,Si in S:
    if base.identity(compose(compose(compose(Si,Ri),Si),Ri)):
     valid.append((tr,ts))
  if valid:
   origin=valid[0][0]+valid[0][1]
   def xor(a,b):return tuple(x^y for x,y in zip(a,b))
   V={xor(tr+ts,origin) for tr,ts in valid}
   affine=all(xor(a,b) in V for a in V for b in V)
   basis=[];span={(0,)*12}
   if affine:
    for v in sorted(V):
     if v not in span:
      basis.append(v);old=list(span);span.update(xor(x,v) for x in old)
    assert len(span)==len(V)
   print(f"{name}, k=1, reflection X={X}: valid twist pairs={len(valid)}/4096; affine-subspace={affine}; dimension={len(basis) if affine else 'n/a'}.")
   if affine: print(f"  affine origin={origin}; difference basis={basis}")
 print("PASS: all 4096 twist pairs tested over the explicit reflection free blocks.")
 print("LIMIT: only this reflection and this U_r were tested; no global splitting conclusion.")
def d8mm(A,B):
 return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
def d8mod(A):return tuple(tuple(x%2 for x in row) for row in A)
if __name__=="__main__":main()
