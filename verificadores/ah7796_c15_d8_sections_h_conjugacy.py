#!/usr/bin/env python3
"""AH.7.796-C15: enumerate D8 sections in the exceptional M2/M3, k=1 cases."""
import importlib.util
from pathlib import Path
from itertools import product

def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
base=load("ah790","ah7790_c15_full_s4_coxeter_lifts.py")
sec=load("ah791","ah7791_c15_s4_sections_h_conjugacy.py")
ah=sec.ah;ext=sec.ext
VEC=list(product(range(2),repeat=3))
I3=((1,0,0),(0,1,0),(0,0,1));I2=((1,0),(0,1))
def mm(A,B):return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(len(B)))%2 for j in range(len(B[0]))) for i in range(len(A)))
ID=(I3,I2)
def mul(x,y):return mm(x[0],y[0]),mm(x[1],y[1])
def power(x,n):
 z=ID
 for _ in range(n):z=mul(z,x)
 return z
def order(x):
 return next(n for n in range(1,9) if power(x,n)==ID)
def key(F):return tuple(F(x) for x in base.GEN)
def compose(F,G):return base.compose(F,G)
def main():
 cases=[("M2",1),("M3",1)]
 taus=list(product(range(2),repeat=6))
 for name,k in cases:
  qs=base.data(name,k);qmod=ah.split_data(name,k);G=set(ah.liftable(name,k))
  assert len(G)==8
  pair=None
  for r,s in product(G,repeat=2):
   if order(r)==4 and order(s)==2 and mul(mul(s,r),s)==power(r,3):
    pair=(r,s);break
  assert pair is not None,(name,k,"D8 generators")
  r,s=pair
  def lifts(g,n):
   A,B=g;out=[]
   for U,F,_ in ext.center_candidates(qmod,A,B):
    for tau in taus:
     try:
      L=base.exact_lift(qs,A,B,U,F,tau)
     except AssertionError:
      # A finite mod-2 center candidate need not admit this integral lift.
      continue
     if base.identity(base.power(L,n)):out.append(L)
   return out
  R=lifts(r,4);S=lifts(s,2)
  assert R and S,(name,k,len(R),len(S))
  sections=[]
  for x in R:
   for y in S:
    # s r s r = 1 is equivalent to srs=r^{-1}, given s^2=1.
    if base.identity(compose(compose(compose(y,x),y),x)):
     sections.append((x,y))
  assert sections,(name,k,"no D8 sections")
  keys=[tuple(key(L) for L in sec0) for sec0 in sections]
  lookup={v:i for i,v in enumerate(keys)}
  h_orbit={};orbit_sizes=[]
  for i,S0 in enumerate(sections):
   if i in h_orbit:continue
   oi=len(orbit_sizes);orb=set()
   for tau in taus:
    H=sec.twist(tau)
    T=tuple(compose(compose(H,L),H) for L in S0)
    kk=tuple(key(L) for L in T)
    assert kk in lookup,(name,k,"H conjugate section missing")
    j=lookup[kk];orb.add(j);h_orbit[j]=oi
   orbit_sizes.append(len(orb))
  assert len(h_orbit)==len(sections)
  hist={n:orbit_sizes.count(n) for n in sorted(set(orbit_sizes))}
  print(f"{name}, k={k}: D8 sections={len(sections)}; H-orbits={len(orbit_sizes)}; H-orbit histogram={hist}; lift counts R={len(R)}, S={len(S)}.")
 print("PASS: exact D8 section relations and H-conjugacy orbits verified for M2/M3, k=1.")
 print("LIMIT: conjugation by C0=Gamma(2) and by full Aut(N) remains for a subsequent stage.")
if __name__=="__main__":main()
