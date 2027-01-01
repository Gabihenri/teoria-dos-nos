#!/usr/bin/env python3
"""AH.7.810-C15: joint invariants of pairs of free-center matrices."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
prev=load("ah809","ah7809_c15_free_center_conjugacy_invariants.py")
d8=prev.d8;base=prev.base;ah=prev.ah;ext=prev.ext
def mm(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
def sub(A,B):return tuple(tuple(A[i][j]-B[i][j] for j in range(2)) for i in range(2))
def comm(A,B):return mm(mm(mm(A,B),prev.inv(A)),prev.inv(B))
def signature(A,B):
 AB=mm(A,B);BA=mm(B,A);C=comm(A,B)
 return (prev.trace(A),prev.det(A),prev.trace(B),prev.det(B),
         prev.trace(AB),prev.trace(BA),prev.trace(C),prev.det(C),
         prev.trace(sub(AB,BA)))
def main():
 Us=sorted({((a,b),(c,d)) for a,b,c,d in product(range(-2,3),repeat=4)
  if abs(a*d-b*c)==1 and a%2==1 and b%2==0 and c%2==0 and d%2==1})
 assert len(Us)==20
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
  pairs=[(prev.center_free_matrix(x),prev.center_free_matrix(y)) for x,y in sections]
  hist={}
  for A,B in pairs:hist[signature(A,B)]=hist.get(signature(A,B),0)+1
  print(f"{name}, k=1: {len(sections)} sections; {len(hist)} joint signatures.")
  for sig,count in sorted(hist.items()):print(f"  multiplicity={count}; signature={sig}")
  # Verify every signature is invariant under simultaneous conjugation.
  for U in Us:
   Ui=prev.inv(U)
   for A,B in pairs:
    Ap=mm(mm(U,A),Ui);Bp=mm(mm(U,B),Ui)
    assert signature(A,B)==signature(Ap,Bp)
 print("PASS: joint signatures invariant under all 20 sampled Gamma(2) conjugators.")
 print("LIMIT: a finite set of trace words is not a complete simultaneous GL(2,Z)-conjugacy invariant.")
if __name__=="__main__":main()
