#!/usr/bin/env python3
"""AH.7.820-C15: fibers of finite quadratic lifts over pairing isometries."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ah=load("ah751","ah7751_c15_liftable_pairing_isometries.py")
V=ah.VEC
def center_map(B,U,F):
 def C(z):
  t=z[:2];f=z[2:];bt=ah.mv(B,t);ff=ah.mv(F,f);uf=ah.mv(U,f)
  return (bt[0]^ff[0],bt[1]^ff[1],uf[0],uf[1])
 return C
def main():
 expected={1:(8,1),2:(24,8),3:(24,8)}
 for k,(niso,fiber_size) in expected.items():
  q2=ah.split_data("M2",k);q3=ah.split_data("M3",k)
  fibers={}
  for A,B in ah.ISO:
   for U in ah.GL2:
    for bits in product(range(2),repeat=4):
     F=((bits[0],bits[1]),(bits[2],bits[3]))
     C=center_map(B,U,F)
     if all(q3(ah.mv(A,u))==C(q2(u)) for u in V):
      fibers[(A,B)]=fibers.get((A,B),0)+1
  assert len(fibers)==niso,(k,len(fibers))
  hist={}
  for m in fibers.values():hist[m]=hist.get(m,0)+1
  assert hist=={fiber_size:niso},(k,hist)
  print(f"k={k}: pairing isometries={niso}; compatible (U,F) per isometry={fiber_size}; total maps={sum(fibers.values())}")
  # Check all compatible center maps are invertible on F2^4.
  for A,B in fibers:
   maps=[]
   for U in ah.GL2:
    for bits in product(range(2),repeat=4):
     F=((bits[0],bits[1]),(bits[2],bits[3]))
     C=center_map(B,U,F)
     if all(q3(ah.mv(A,u))==C(q2(u)) for u in V):maps.append((U,F,C))
   assert len(maps)==fiber_size
   for U,F,C in maps:assert len({C(z) for z in product(range(2),repeat=4)})==16
 print("PASS: every finite pairing isometry has a uniform fiber of compatible center maps.")
 print("LIMIT: fiber multiplicity classifies finite quadratic lifts only; it does not establish integral liftability.")
if __name__=="__main__":main()
