#!/usr/bin/env python3
"""AH.7.793-C15: test standard generators of Gamma(2) on S4-section H-orbits."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
base=load("ah790","ah7790_c15_full_s4_coxeter_lifts.py")
sec=load("ah791","ah7791_c15_s4_sections_h_conjugacy.py")
ah=sec.ah;ext=sec.ext
I3=((1,0,0),(0,1,0),(0,0,1));I2=((1,0),(0,1));F0=((0,0),(0,0))
GAMMA2_GENERATORS=[
 ((-1,0),(0,-1)), # -I
 ((1,2),(0,1)),   # upper unipotent square
 ((1,0),(2,1)),   # lower unipotent square
 ((-1,0),(0,1)),  # determinant -1 reflection
]
perms=sec.perms;taus=sec.taus
def skey(S):return tuple(sec.key(L) for L in S)
def compose(F,G):return base.compose(F,G)
def inv_lift(qs,C,U):
 Uinv=base.inv_unimodular(U)
 Finv=tuple(tuple((-sum(F0[i][r]*Uinv[r][j] for r in range(2)))%2 for j in range(2)) for i in range(2))
 def Cinv_center(z):return base.center_map(I2,Finv,Uinv,z)
 def Cinv(x):
  u,z=x;h=C((u,(0,0,0,0)))[1]
  return u,Cinv_center(base.zsub(z,h))
 assert base.identity(compose(C,Cinv)) and base.identity(compose(Cinv,C))
 return Cinv
def main():
 cases=[("M1",k) for k in range(1,9)]+[("M2",k) for k in range(2,9)]+[("M3",k) for k in range(2,9)]
 for name,k in cases:
  qs=base.data(name,k);qmod=ah.split_data(name,k)
  lifts=[]
  for p in perms:
   A,B=base.affine_pair(p);one=[]
   for U,F,_ in ext.center_candidates(qmod,A,B):
    for tau in taus:
     L=base.exact_lift(qs,A,B,U,F,tau)
     if base.identity(base.power(L,2)):one.append(L)
   lifts.append(one)
  s1,s2,s3=lifts;sections=[]
  for x in s1:
   for y in s2:
    if not base.identity(base.power(compose(x,y),3)):continue
    for z in s3:
     if base.identity(base.power(compose(y,z),3)) and base.equal_maps(compose(x,z),compose(z,x)):
      sections.append((x,y,z))
  assert len(sections)==512
  lookup={skey(S):i for i,S in enumerate(sections)}
  orbit_index={};reps=[]
  for i,S in enumerate(sections):
   if i in orbit_index:continue
   oi=len(reps);reps.append(S)
   for tau in taus:
    H=sec.twist(tau);T=tuple(compose(compose(H,L),H) for L in S)
    orbit_index[lookup[skey(T)]]=oi
  assert len(reps)==8 and len(orbit_index)==512
  for U in GAMMA2_GENERATORS:
   assert abs(base.det2(U))==1
   C=base.exact_lift(qs,I3,I2,U,F0,(0,0,0,0,0,0))
   Ci=inv_lift(qs,C,U)
   induced=[]
   for i,S in enumerate(reps):
    T=tuple(compose(compose(C,L),Ci) for L in S)
    assert skey(T) in lookup,(name,k,U,"conjugate section missing")
    induced.append(orbit_index[lookup[skey(T)]])
   assert induced==list(range(8)),(name,k,U,induced)
  print(f"{name}, k={k}: all four Gamma(2) generators act trivially on the eight H-orbits.")
 print("PASS: the standard generating set of Gamma(2) acts trivially in all 21 encoded cases.")
 print("LIMIT: this concerns the induced action on H-orbits, not the full integral group extension or original C15.")
if __name__=="__main__":main()
