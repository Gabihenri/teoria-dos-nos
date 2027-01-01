#!/usr/bin/env python3
"""AH.7.824-C15: audit the fixed-reflection D8 twist fiber against all relations."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ah802=load("ah802","ah7802_c15_reflection_twist_obstruction.py")
d8=ah802.d8;base=ah802.base
def compose(f,g):return base.compose(f,g)
def keypair(tr,ts):return tr+ts
def affine_data(points):
 if not points:return False,None,None
 origin=min(points)
 diffs={tuple(a^b for a,b in zip(x,origin)) for x in points}
 span={(0,)*12}
 for v in sorted(diffs):
  if v not in span:
   old=list(span);span.update(tuple(a^b for a,b in zip(x,v)) for x in old)
 return len(span)==len(diffs),origin,len(span).bit_length()-1
def main():
 assert ah802.d8mod(ah802.X)==((1,0),(0,1))
 assert ah802.d8mm(ah802.Us,ah802.Ur)==ah802.X
 assert ah802.d8mm(ah802.X,ah802.X)==((1,0),(0,1))
 for name in ("M2","M3"):
  R=ah802.make_family(name,1,ah802.get_pair(name,1)[0],ah802.Ur)
  S=ah802.make_family(name,1,ah802.get_pair(name,1)[1],ah802.Us)
  R4=[(t,L) for t,L in R if base.identity(base.power(L,4))]
  S2=[(t,L) for t,L in S if base.identity(base.power(L,2))]
  all_valid=[]
  for tr,RL in R4:
   for ts,SL in S2:
    if base.identity(compose(compose(compose(SL,RL),SL),RL)):
     all_valid.append(keypair(tr,ts))
  old_rel_only=[]
  for tr,RL in R:
   for ts,SL in S:
    if base.identity(compose(compose(compose(SL,RL),SL),RL)):
     old_rel_only.append(keypair(tr,ts))
  affine,origin,dim=affine_data(all_valid)
  print(f"{name}, k=1, X={ah802.X}: raw twists={len(R)*len(S)}; R^4 lifts={len(R4)}; S^2 lifts={len(S2)}.")
  print(f"  SRSR-only pairs={len(old_rel_only)}; full D8 sections={len(all_valid)}; affine={affine}; dimension={dim}.")
  assert set(all_valid).issubset(set(old_rel_only))
  if all_valid:
   assert affine and len(all_valid)==2**dim
   print(f"  full-relation affine origin={origin}")
 print("PASS: recomputed the fixed-reflection fiber using all three D8 relations.")
 print("LIMIT: one reflection X and one U_r only; this does not classify all integral D8 sections.")
if __name__=="__main__":main()
