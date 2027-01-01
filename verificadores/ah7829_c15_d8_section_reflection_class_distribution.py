#!/usr/bin/env python3
"""AH.7.829-C15: distribution of bounded D8 sections across Gamma(2) reflection classes."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ah796=load("ah796","ah7796_c15_d8_sections_h_conjugacy.py")
ah802=load("ah802","ah7802_c15_reflection_twist_obstruction.py")
ah826=load("ah826","ah7826_c15_involutions_gamma2_classification.py")
base=ah796.base;ah=ah796.ah;ext=ah796.ext;d8=ah796
WINDOW=range(-2,3);TAUS=list(product(range(2),repeat=6))
def mod(A):return tuple(tuple(x%2 for x in row) for row in A)
def key(F):return tuple(F(x) for x in base.GEN)
def build(name,k,g,order):
 qs,_,_=d8.data_basis(name,k);qmod=ah.split_data(name,k);A,B=g;out={}
 for Uraw,Fraw,_ in ext.center_candidates(qmod,A,B):
  B2,U2,F=d8.transform_center_candidate(name,k,B,Uraw,Fraw)
  for a,b,c,d in product(WINDOW,repeat=4):
   U=((a,b),(c,d))
   if abs(base.det2(U))!=1 or mod(U)!=U2:continue
   for tau in TAUS:
    L=base.exact_lift(qs,A,B2,U,F,tau)
    if base.identity(base.power(L,order)):
     out[key(L)]=(U,L)
 return list(out.values())
def reflection_label(X):
 if X==ah826.I:return ("I",)
 if X==((-1,0),(0,-1)):return ("-I",)
 p=ah826.eigvec(X,1);q=ah826.eigvec(X,-1)
 P=((p[0],q[0]),(p[1],q[1]))
 assert abs(ah826.det(P))==1
 assert ah826.mm(ah826.mm(P,ah826.D),ah826.inv(P))==X
 return ah826.mod(P)
def main():
 for name in ("M2","M3"):
  k=1;r,s=ah802.get_pair(name,k)
  R=build(name,k,r,4);S=build(name,k,s,2)
  assert len(R)==256 and len(S)==64,(name,len(R),len(S))
  hist={};valid=0
  for Ur,RL in R:
   for Us,SL in S:
    if not base.identity(base.compose(base.compose(base.compose(SL,RL),SL),RL)):continue
    X=base.mm(Us,base.inv_unimodular(Ur))
    assert base.mm(X,X)==((1,0),(0,1)) and mod(X)==((1,0),(0,1))
    label=reflection_label(X)
    hist[label]=hist.get(label,0)+1;valid+=1
  assert valid==1024,(name,valid)
  assert sum(hist.values())==1024
  print(f"{name}, k=1: complete bounded D8 sections={valid}; reflection-class distribution:")
  for label,n in sorted(hist.items(),key=lambda z:str(z[0])):print(f"  {label}: {n}")
  assert len(hist)>=1
 print("PASS: every one of the 1024 bounded D8 sections is assigned to an exact Gamma(2)-conjugacy class of its free-block reflection.")
 print("LIMIT: distribution is only for |U_ij|<=2; it is not a global classification of all integral sections.")
if __name__=="__main__":main()
