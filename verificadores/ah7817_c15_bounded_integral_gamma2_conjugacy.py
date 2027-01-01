#!/usr/bin/env python3
"""AH.7.817-C15: bounded exact search for integral Gamma(2) conjugacies."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
prev=load("ah815","ah7815_c15_gamma2_congruence_orbits.py")
d8=prev.d8;base=prev.base;ah=prev.ah;ext=prev.ext
def mm(A,B):
 return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def inv_unimod(A):
 d=det(A);assert d in (1,-1)
 return ((d*A[1][1],-d*A[0][1]),(-d*A[1][0],d*A[0][0]))
def conjugate(X,pair):
 Xi=inv_unimod(X)
 return mm(mm(X,pair[0]),Xi),mm(mm(X,pair[1]),Xi)
def pairs_for(name):
 k=1;qs,_,_=d8.data_basis(name,k);qmod=ah.split_data(name,k);G=set(ah.liftable(name,k))
 r,s=next((r,s) for r,s in product(G,repeat=2)
  if d8.order(r)==4 and d8.order(s)==2 and d8.mul(d8.mul(s,r),s)==d8.power(r,3))
 def lifts(g,order):
  A,B=g;out=[]
  for U,F,_ in ext.center_candidates(qmod,A,B):
   B2,U2,F2=d8.transform_center_candidate(name,k,B,U,F)
   for Uint in d8.integral_lifts(U2):
    for tau in product(range(2),repeat=6):
     L=base.exact_lift(qs,A,B2,Uint,F2,tau)
     if base.identity(base.power(L,order)):out.append(L)
  return out
 R=lifts(r,4);S=lifts(s,2)
 sections=[(x,y) for x in R for y in S if base.identity(base.compose(base.compose(base.compose(y,x),y),x))]
 assert len(sections)==1024
 return sorted({(prev.prev.prev.prev.prev.center_free_matrix(x),prev.prev.prev.prev.prev.center_free_matrix(y)) for x,y in sections})
def main():
 BOUND=8
 Xs=[]
 for a,b,c,d in product(range(-BOUND,BOUND+1),repeat=4):
  X=((a,b),(c,d))
  if det(X) in (1,-1) and a%2==1 and b%2==0 and c%2==0 and d%2==1:
   Xs.append(X)
 print(f"search bound={BOUND}; candidate Gamma(2) conjugators={len(Xs)}")
 for name in ("M2","M3"):
  pairs=pairs_for(name);assert len(pairs)==16
  unseen=set(pairs);orbits=[]
  while unseen:
   p=min(unseen);orb={q for q in pairs if any(conjugate(X,p)==q for X in Xs)}
   assert p in orb
   orbits.append(orb);unseen-=orb
  sizes=sorted(map(len,orbits))
  print(f"{name}: 16 pairs; bounded integral Gamma(2) orbit sizes={sizes}; bounded orbit count={len(orbits)}.")
  # Verify every claimed connection by an explicit determinant ±1 witness.
  for orb in orbits:
   rep=min(orb)
   for q in orb:
    assert any(conjugate(X,rep)==q for X in Xs)
 print("PASS: all reported mergers have explicit X in GL(2,Z), X≡I mod 2, with determinant ±1.")
 print("LIMIT: absence of a conjugator in the entry box [-8,8]^4 is not a proof of non-conjugacy; reported orbits are only bounded-search components.")
if __name__=="__main__":main()
