#!/usr/bin/env python3
"""AH.7.812-C15: simultaneous centralizers of free-center matrix pairs."""
import importlib.util
from pathlib import Path
from itertools import product
from fractions import Fraction
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
prev=load("ah810","ah7810_c15_joint_free_center_invariants.py")
d8=prev.d8;base=prev.base;ah=prev.ah;ext=prev.ext
def mm(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
def sub(A,B):return tuple(tuple(A[i][j]-B[i][j] for j in range(2)) for i in range(2))
def comm_eq_rows(A,B):
 # Unknown X=(x11,x12,x21,x22), impose XA=AX and XB=BX.
 rows=[]
 for M in (A,B):
  # coefficients of X M - M X, row-major entries.
  for i in range(2):
   for j in range(2):
    row=[]
    for p,q in ((0,0),(0,1),(1,0),(1,1)):
     E=tuple(tuple(int((r,c)==(p,q)) for c in range(2)) for r in range(2))
     D=sub(mm(E,M),mm(M,E))
     row.append(D[i][j])
    rows.append(row)
 return rows
def rank_q(rows):
 a=[[Fraction(x) for x in row] for row in rows];r=0
 for c in range(4):
  p=next((i for i in range(r,len(a)) if a[i][c]),None)
  if p is None:continue
  a[r],a[p]=a[p],a[r];v=a[r][c];a[r]=[x/v for x in a[r]]
  for i in range(len(a)):
   if i!=r and a[i][c]:
    v=a[i][c];a[i]=[x-v*y for x,y in zip(a[i],a[r])]
  r+=1
 return r
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def trace(A):return A[0][0]+A[1][1]
def sig(A,B):
 AB=mm(A,B);BA=mm(B,A);C=mm(mm(mm(A,B),prev.prev.inv(A)),prev.prev.inv(B))
 return (trace(A),det(A),trace(B),det(B),trace(AB),trace(BA),trace(C),det(C),trace(sub(AB,BA)))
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
  hist={}
  for x,y in sections:
   A=prev.prev.center_free_matrix(x);B=prev.prev.center_free_matrix(y)
   signature=sig(A,B)
   dim=4-rank_q(comm_eq_rows(A,B))
   sample=sum(mm(mm(U,A),prev.prev.inv(U))==A and mm(mm(U,B),prev.prev.inv(U))==B for U in Us)
   hist.setdefault((signature,dim,sample),0);hist[(signature,dim,sample)]+=1
  print(f"{name}, k=1: joint signature / rational centralizer dimension / sampled Gamma(2) stabilizer:")
  for key,count in sorted(hist.items()):print(f"  count={count}; data={key}")
  # The scalar matrices ±I always centralize every pair; both lie in Gamma(2).
  assert all(key[1]>=1 and key[2]>=2 for key in hist)
 print("PASS: exact rational centralizer dimensions and 20-element sampled stabilizers computed.")
 print("LIMIT: dimension one implies only scalar rational centralizers, hence integral GL(2,Z) centralizer {±I}; higher dimensions require separate integral analysis.")
if __name__=="__main__":main()
