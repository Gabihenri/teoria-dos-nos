#!/usr/bin/env python3
"""AH.7.797-C15: test Gamma(2) generators on bounded D8 section sample."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
d8=load("ah796","ah7796_c15_d8_sections_h_conjugacy.py")
base=d8.base;sec=d8.sec;ah=d8.ah;ext=d8.ext
I3=d8.I3;I2=d8.I2
GAMMA2=[((-1,0),(0,-1)),((1,2),(0,1)),((1,0),(2,1)),((-1,0),(0,1))]
def main():
 for name in ("M2","M3"):
  k=1;qs,S790,Sinv790=d8.data_basis(name,k);qmod=ah.split_data(name,k)
  G=set(ah.liftable(name,k));r=s=None
  for rr,ss in product(G,repeat=2):
   if d8.order(rr)==4 and d8.order(ss)==2 and d8.mul(d8.mul(ss,rr),ss)==d8.power(rr,3):r,s=rr,ss;break
  def lifts(g,n):
   A,B=g;out=[]
   for U,F,_ in ext.center_candidates(qmod,A,B):
    B2,U2,F2=d8.transform_center_candidate(name,k,B,U,F)
    for Uint in d8.integral_lifts(U2):
     for tau in product(range(2),repeat=6):
      L=base.exact_lift(qs,A,B2,Uint,F2,tau)
      if base.identity(base.power(L,n)):out.append(L)
   return out
  R=lifts(r,4);S=lifts(s,2);sections=[]
  for x in R:
   for y in S:
    if base.identity(d8.compose(d8.compose(d8.compose(y,x),y),x)):sections.append((x,y))
  keys=[tuple(d8.key(L) for L in pair) for pair in sections];lookup={v:i for i,v in enumerate(keys)}
  h_orbit={};reps=[]
  for i,pair in enumerate(sections):
   if i in h_orbit:continue
   oi=len(reps);reps.append(pair)
   for tau in product(range(2),repeat=6):
    H=sec.twist(tau);T=tuple(d8.compose(d8.compose(H,L),H) for L in pair)
    h_orbit[lookup[tuple(d8.key(L) for L in T)]]=oi
  assert len(reps)==32
  for U in GAMMA2:
   images=[];outside=0
   for pair in reps:
    C=base.exact_lift(qs,I3,I2,U,((0,0),(0,0)),(0,0,0,0,0,0))
    Uinv=base.inv_unimodular(U)
    def Ci_center(z):return base.center_map(I2,((0,0),(0,0)),Uinv,z)
    def Ci(x):
     v,z=x;h=C((v,(0,0,0,0)))[1]
     return v,Ci_center(base.zsub(z,h))
    assert base.identity(base.compose(C,Ci)) and base.identity(base.compose(Ci,C))
    T=tuple(base.compose(base.compose(C,L),Ci) for L in pair)
    kk=tuple(d8.key(L) for L in T)
    if kk not in lookup:outside+=1
    else:images.append(h_orbit[lookup[kk]])
   print(f"{name}: Gamma2 generator U={U}; images inside bounded sample={len(images)}/32; outside={outside}.")
   if outside==0:assert len(set(images))==32
  print(f"{name}: bounded sample has {len(sections)} sections and {len(reps)} H-orbits.")
 print("PASS: Gamma(2) generator conjugations evaluated against the bounded D8 sample.")
 print("LIMIT: if any image exits the sample, no action on the full D8 section set is inferred.")
if __name__=="__main__":main()
