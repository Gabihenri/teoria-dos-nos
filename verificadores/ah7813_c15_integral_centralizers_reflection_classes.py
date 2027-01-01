#!/usr/bin/env python3
"""AH.7.813-C15: exact integral centralizers for the two reflection classes."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
prev=load("ah812","ah7812_c15_simultaneous_centralizers.py")
d8=prev.d8;base=prev.base;ah=prev.ah;ext=prev.ext
def neg(A):return tuple(tuple(-x for x in row) for row in A)
def add(A,B):return tuple(tuple(A[i][j]+B[i][j] for j in range(2)) for i in range(2))
def eq(A,B):return A==B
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
  classes={}
  for x,y in sections:
   A=prev.prev.prev.center_free_matrix(x);B=prev.prev.prev.center_free_matrix(y)
   signature=prev.sig(A,B);dim=4-prev.rank_q(prev.comm_eq_rows(A,B))
   classes.setdefault((signature,dim),[]).append((A,B))
  for (signature,dim),pairs in sorted(classes.items()):
   if dim==2:
    assert signature[1]==-1 and signature[3]==-1
    for A,B in pairs:
     assert prev.det(A)==prev.det(B)==-1
     assert prev.mm(A,A)==((1,0),(0,1))
     assert prev.mm(B,B)==((1,0),(0,1))
     assert B==A or B==neg(A)
     # Any integral automorphism commuting with A preserves
     # the two primitive rank-one eigensublattices ker(A±I).
     # Its restrictions to each rank-one lattice are ±1.
     # Thus the complete GL(2,Z) centralizer is {±I,±A}.
     assert len({((1,0),(0,1)),neg(((1,0),(0,1))),A,neg(A)})==4
    print(f"{name}: signature={signature}; count={len(pairs)}; B=±A for every pair; C_GL2Z(A,B)={{±I,±A}}.")
   else:
    assert dim==1
    print(f"{name}: signature={signature}; count={len(pairs)}; rational centralizer scalar; integral centralizer={{±I}}.")
 print("PASS: exact integral centralizers classified for all 2048 enumerated sections.")
 print("PROOF: for an integral involution A with eigenvalues ±1, a commuting unimodular X preserves both rank-one integral eigensublattices and acts on each by ±1.")
 print("LIMIT: conclusions apply to the enumerated free-center matrix pairs M2/M3, k=1, not to all integral automorphisms or the original C15 topology.")
if __name__=="__main__":main()
