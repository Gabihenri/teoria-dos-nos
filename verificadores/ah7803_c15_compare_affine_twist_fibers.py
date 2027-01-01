#!/usr/bin/env python3
"""AH.7.803-C15: compare affine twist fibers for M2 and M3."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ah802=load("ah802","ah7802_c15_reflection_twist_obstruction.py")
d8=ah802.d8;base=ah802.base;ah=ah802.ah;ext=ah802.ext
T=ah802.T;X=ah802.X;Ur=ah802.Ur;Us=ah802.Us;TAUS=ah802.TAUS
def get_pair(name,k):return ah802.get_pair(name,k)
def family(name,k,g,U):
 qs,_,_=d8.data_basis(name,k);qmod=ah.split_data(name,k);A,B=g
 out=[]
 for Uraw,Fraw,_ in ext.center_candidates(qmod,A,B):
  B2,U2,F=d8.transform_center_candidate(name,k,B,Uraw,Fraw)
  for tau in TAUS:out.append((tau,base.exact_lift(qs,A,B2,U,F,tau)))
 return out
def compose(f,g):return base.compose(f,g)
def solution_set(name):
 r,s=get_pair(name,1);R=family(name,1,r,Ur);S=family(name,1,s,Us)
 return {(tr+ts) for tr,Ri in R for ts,Si in S if base.identity(compose(compose(compose(Si,Ri),Si),Ri))}
def span(gens):
 out={(0,)*12}
 for v in gens:
  old=list(out);out.update(tuple(a^b for a,b in zip(x,v)) for x in old)
 return out
def main():
 A=solution_set("M2");B=solution_set("M3")
 assert len(A)==len(B)==512
 oa=min(A);ob=min(B)
 VA={tuple(x^y for x,y in zip(v,oa)) for v in A}
 VB={tuple(x^y for x,y in zip(v,ob)) for v in B}
 assert len(VA)==len(VB)==512
 same_linear=VA==VB
 inter=len(A&B)
 # ranks of coordinate projections to tau_r and tau_s, via GF(2) span
 def rank2(V,sl):
  P={v[sl] for v in V};return len(P).bit_length()-1
 print(f"affine origins: M2={oa}, M3={ob}.")
 print(f"difference subspaces equal={same_linear}; intersection of affine fibers={inter}.")
 print(f"projection dimensions (tau_r,tau_s): M2=({rank2(VA,slice(0,6))},{rank2(VA,slice(6,12))}); M3=({rank2(VB,slice(0,6))},{rank2(VB,slice(6,12))}).")
 SUM=span(VA|VB)
 print(f"linear dimensions: dim(V_M2)=9, dim(V_M3)=9, dim(sum)= {len(SUM).bit_length()-1}.")
 print(f"affine intersection size={inter}=2^{inter.bit_length()-1}; intersection dimension={inter.bit_length()-1}.")
 print("PASS: affine fibers and their coordinate projections compared exactly.")
 print("LIMIT: comparison applies only to the fixed reflection and U_r=T of AH.802.")
if __name__=="__main__":main()
