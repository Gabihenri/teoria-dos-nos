#!/usr/bin/env python3
"""AH.7.799-C15: coupled D8 section equations in a finite integral window."""
import importlib.util
from pathlib import Path
from itertools import product

def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
d8=load("ah796","ah7796_c15_d8_sections_h_conjugacy.py")
base=d8.base;ah=d8.ah;ext=d8.ext
I3=((1,0,0),(0,1,0),(0,0,1))
TAUS=list(product(range(2),repeat=6))
WINDOW=range(-2,3)
def compose(f,g):return base.compose(f,g)
def map_key(f):return tuple(f(x) for x in base.GEN)
def build_lifts(name,k,g,order):
 qs,_,_=d8.data_basis(name,k);qmod=ah.split_data(name,k)
 A,B=g;out={}
 for Uraw,Fraw,_ in ext.center_candidates(qmod,A,B):
  B2,U2,F=d8.transform_center_candidate(name,k,B,Uraw,Fraw)
  for a,b,c,d in product(WINDOW,repeat=4):
   U=((a,b),(c,d))
   if abs(a*d-b*c)!=1:continue
   if tuple(tuple(x%2 for x in row) for row in U)!=U2:continue
   for tau in TAUS:
    L=base.exact_lift(qs,A,B2,U,F,tau)
    if base.identity(base.power(L,order)):
     out[map_key(L)]=L
 return list(out.values())
def main():
 for name in ("M2","M3"):
  k=1;G=set(ah.liftable(name,k));pair=None
  for r,s in product(G,repeat=2):
   if d8.order(r)==4 and d8.order(s)==2 and d8.mul(d8.mul(s,r),s)==d8.power(r,3):
    pair=(r,s);break
  assert pair is not None
  r,s=pair
  R=build_lifts(name,k,r,4);S=build_lifts(name,k,s,2)
  assert len(R)==256 and len(S)==64,(name,len(R),len(S))
  s_keys={map_key(x):x for x in S}
  sections=[]
  # (S R)^2=1 is tested as S R S R=1; both generators already
  # satisfy their individual order relations.
  for x in R:
   for y in S:
    if base.identity(compose(compose(compose(y,x),y),x)):
     sections.append((x,y))
  assert sections,(name,"no coupled D8 sections")
  # Check uniqueness and record exact finite-window counts.
  keys={(map_key(x),map_key(y)) for x,y in sections}
  assert len(keys)==len(sections)
  print(f"{name}, k=1: R-lifts={len(R)}, S-lifts={len(S)}, coupled D8 sections={len(sections)}.")
  print(f"{name}: coupled equations tested: R^4=1, S^2=1, SRSR=1; all {len(sections)} retained pairs satisfy the exact presentation.")
 print("PASS: coupled D8 section equations verified in the integral window |U_ij|<=2.")
 print("LIMIT: this finite window does not exhaust the infinite congruence cosets; no global section count or splitting conclusion.")
if __name__=="__main__":main()
