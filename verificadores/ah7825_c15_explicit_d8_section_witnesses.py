#!/usr/bin/env python3
"""AH.7.825-C15: extract explicit complete D8 section witnesses in M2/M3."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ah802=load("ah802","ah7802_c15_reflection_twist_obstruction.py")
ah799=load("ah799","ah7799_c15_coupled_d8_section_equations.py")
d8=ah799.d8;base=ah799.base;ah=ah799.ah;ext=ah799.ext
WINDOW=range(-2,3);TAUS=ah799.TAUS
def mod2(A):return tuple(tuple(x%2 for x in row) for row in A)
def make_family(name,k,g,order):
 qs,_,_=d8.data_basis(name,k);qmod=ah.split_data(name,k);A,B=g;out=[]
 for Uraw,Fraw,_ in ext.center_candidates(qmod,A,B):
  B2,U2,F=d8.transform_center_candidate(name,k,B,Uraw,Fraw)
  for a,b,c,d in product(WINDOW,repeat=4):
   U=((a,b),(c,d))
   if abs(a*d-b*c)!=1 or mod2(U)!=U2:continue
   for tau in TAUS:
    L=base.exact_lift(qs,A,B2,U,F,tau)
    if base.identity(base.power(L,order)):out.append((U,tau,L))
 return out
def compose(f,g):return base.compose(f,g)
def main():
 for name in ("M2","M3"):
  k=1;r,s=ah802.get_pair(name,k)
  R=make_family(name,k,r,4);S=make_family(name,k,s,2)
  witness=None
  for Ur,tr,RL in R:
   for Us,ts,SL in S:
    if base.identity(compose(compose(compose(SL,RL),SL),RL)):
     witness=(Ur,tr,RL,Us,ts,SL);break
   if witness:break
  assert witness is not None,(name,len(R),len(S))
  Ur,tr,RL,Us,ts,SL=witness
  assert mod2(Ur)==mod2(Us)
  assert base.identity(base.power(RL,4))
  assert base.identity(base.power(SL,2))
  assert base.identity(compose(compose(compose(SL,RL),SL),RL))
  print(f"{name}, k=1: |R-family|={len(R)}; |S-family|={len(S)}.")
  print(f"  U_r={Ur}; tau_r={tr}")
  print(f"  U_s={Us}; tau_s={ts}")
  print("  PASS: exact integral D8 relations R^4=S^2=SRSR=1.")
 print("PASS: explicit integral section witnesses extracted for both M2 and M3.")
 print("LIMIT: proves existence in these encoded auxiliary models at k=1; not exhaustive classification and not a result about original C15.")
if __name__=="__main__":main()
