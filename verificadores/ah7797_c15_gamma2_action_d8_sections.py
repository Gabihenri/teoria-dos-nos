#!/usr/bin/env python3
"""AH.7.797-C15: Gamma(2) action on bounded D8-section H-orbits."""
import importlib.util
from pathlib import Path
from itertools import product

def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
d8=load("ah796","ah7796_c15_d8_sections_h_conjugacy.py")
base=d8.base;sec=d8.sec;ah=d8.ah;ext=d8.ext
I3=((1,0,0),(0,1,0),(0,0,1));I2=((1,0),(0,1));F0=((0,0),(0,0))
GAMMA2_GENERATORS=[
 ((-1,0),(0,-1)),
 ((1,2),(0,1)),
 ((1,0),(2,1)),
 ((-1,0),(0,1)),
]
def compose(F,G):return base.compose(F,G)
def skey(S):return tuple(d8.key(L) for L in S)
def center_inverse(qs,C,U):
 Ui=base.inv_unimodular(U)
 Fi=tuple(tuple((-sum(F0[i][r]*Ui[r][j] for r in range(2)))%2 for j in range(2)) for i in range(2))
 def Ci_center(z):return base.center_map(I2,Fi,Ui,z)
 def Ci(x):
  u,z=x;h=C((u,(0,0,0,0)))[1]
  return u,Ci_center(base.zsub(z,h))
 assert base.identity(compose(C,Ci)) and base.identity(compose(Ci,C))
 return Ci
def main():
 for name in ("M2","M3"):
  k=1;qs,_,_=d8.data_basis(name,k);qmod=ah.split_data(name,k)
  G=set(ah.liftable(name,k));pair=None
  for r,s in product(G,repeat=2):
   if d8.order(r)==4 and d8.order(s)==2 and d8.mul(d8.mul(s,r),s)==d8.power(r,3):
    pair=(r,s);break
  assert pair is not None
  r,s=pair
  taus=list(product(range(2),repeat=6))
  def lifts(g,n):
   A,B=g;out=[]
   for U,F,_ in ext.center_candidates(qmod,A,B):
    B2,U2,F2=d8.transform_center_candidate(name,k,B,U,F)
    for Uint in d8.integral_lifts(U2):
     for tau in taus:
      L=base.exact_lift(qs,A,B2,Uint,F2,tau)
      if base.identity(base.power(L,n)):out.append(L)
   return out
  R=lifts(r,4);S=lifts(s,2);sections=[]
  for x in R:
   for y in S:
    if base.identity(compose(compose(compose(y,x),y),x)):sections.append((x,y))
  lookup={skey(S0):i for i,S0 in enumerate(sections)}
  orbit_index={};reps=[]
  for i,S0 in enumerate(sections):
   if i in orbit_index:continue
   oi=len(reps);reps.append(S0)
   for tau in taus:
    H=sec.twist(tau);T=tuple(compose(compose(H,L),H) for L in S0)
    kk=skey(T);assert kk in lookup,(name,"H conjugate missing")
    orbit_index[lookup[kk]]=oi
  assert len(reps)==32
  for U in GAMMA2_GENERATORS:
   C=base.exact_lift(qs,I3,I2,U,F0,(0,0,0,0,0,0))
   Ci=center_inverse(qs,C,U)
   induced=[];escaped=[]
   for i,S0 in enumerate(reps):
    T=tuple(compose(compose(C,L),Ci) for L in S0)
    kk=skey(T)
    if kk not in lookup:
     escaped.append(i)
    else:
     induced.append((i,orbit_index[lookup[kk]]))
   print(f"{name}, k=1, U={U}: mapped={len(induced)}/32; escaped bounded set={escaped}.")
   if escaped:
    print("  CONCLUSION: the finite |U_ij|<=2 section list is not Gamma(2)-invariant.")
  print(f"{name}, k=1: Gamma(2) generators tested; bounded-search closure is not established.")
 print("PASS: escape counts from the bounded D8 section search were computed.")
 print("LIMIT: no induced action on all D8 section classes can be concluded; the bounded search is not closed under Gamma(2).")
if __name__=="__main__":main()
