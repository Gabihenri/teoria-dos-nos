#!/usr/bin/env python3
"""AH.7.809-C15: conjugacy invariants on free-center actions of D8 lifts."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
d8=load("ah796","ah7796_c15_d8_sections_h_conjugacy.py")
base=d8.base;sec=d8.sec;ah=d8.ah;ext=d8.ext
I3=((1,0,0),(0,1,0),(0,0,1));I2=((1,0),(0,1))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def mm(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(2)) for j in range(2)) for i in range(2))
def inv(A):
 d=det(A);assert abs(d)==1
 return ((A[1][1]//d,-A[0][1]//d),(-A[1][0]//d,A[0][0]//d))
def trace(A):return A[0][0]+A[1][1]
def center_free_matrix(L):
 # The last two coordinates form the free center quotient.
 cols=[]
 for j in range(2):
  z=tuple(int(i==j+2) for i in range(4))
  image=L(((0,0,0),z))[1]
  assert image[:2]==(0,0)
  cols.append((image[2],image[3]))
 return ((cols[0][0],cols[1][0]),(cols[0][1],cols[1][1]))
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
  sections=[(x,y) for x in R for y in S
   if base.identity(base.compose(base.compose(base.compose(y,x),y),x))]
  assert len(sections)==1024
  pairs=[(center_free_matrix(x),center_free_matrix(y)) for x,y in sections]
  for U0 in Us:
   U0i=inv(U0)
   for (Ur,Us0) in pairs:
    rr=mm(mm(U0,Ur),U0i);ss=mm(mm(U0,Us0),U0i)
    for old,new in ((Ur,rr),(Us0,ss)):
     assert trace(old)==trace(new)
     assert det(old)==det(new)
     assert (trace(old),det(old))==(trace(new),det(new))
  hist={}
  for Ur,Us0 in pairs:
   key=(trace(Ur),det(Ur),trace(Us0),det(Us0))
   hist[key]=hist.get(key,0)+1
  print(f"{name}, k=1: sections={len(sections)}; Gamma(2) conjugators={len(Us)}; distinct paired (trace,det) signatures={len(hist)}.")
  print(f"  signature multiplicities={sorted(hist.values())}")
 print("PASS: trace and determinant of each free-center action are invariant under every tested integral conjugator.")
 print("LIMIT: these are necessary conjugacy invariants, not a complete orbit classification; only 20 Gamma(2) elements sampled.")
if __name__=="__main__":main()
