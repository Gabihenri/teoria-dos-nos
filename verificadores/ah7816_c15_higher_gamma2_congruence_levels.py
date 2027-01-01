#!/usr/bin/env python3
"""AH.7.816-C15: higher-level congruence separation of full GL Gamma(2) pair orbits."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ah815=load("ah815","ah7815_c15_gamma2_congruence_orbits.py")
prev=ah815.prev
d8=prev.d8;base=prev.base;ah=prev.ah;ext=prev.ext
def norm(A,n):return tuple(tuple(x%n for x in row) for row in A)
def main():
 for n in (16,32):
  G2=ah815.generated_gamma2_image(n)
  print(f"mod {n}: generated Gamma(2) image size={len(G2)}")
  for name in ("M2","M3"):
   k=1;qs,_,_=d8.data_basis(name,k);qmod=ah.split_data(name,k);G=set(ah.liftable(name,k))
   r,s=next((r,s) for r,s in product(G,repeat=2)
    if d8.order(r)==4 and d8.order(s)==2 and d8.mul(d8.mul(s,r),s)==d8.power(r,3))
   def lifts(g,order):
    A,B=g;out=[]
    for U,F,_ in ext.center_candidates(qmod,A,B):
     B2,U2,F2=d8.transform_center_candidate(name,k,B,U,F)
     for Uint in d8.integral_lifts(U2):
      for tau in product(range(2),repeat=6):
       L=base.exact_lift(qs,A,B2,Uint,F2,tau)
       if base.identity(base.power(L,order)):out.append(L)
    return out
   R=lifts(r,4);S=lifts(s,2)
   sections=[(x,y) for x in R for y in S if base.identity(base.compose(base.compose(base.compose(y,x),y),x))]
   assert len(sections)==1024
   pairs={(norm(prev.prev.prev.prev.center_free_matrix(x),n),norm(prev.prev.prev.prev.center_free_matrix(y),n)) for x,y in sections}
   keys={min(ah815.pair_action(U,pair,n) for U in G2) for pair in pairs}
   hist={}
   for pair in pairs:
    key=min(ah815.pair_action(U,pair,n) for U in G2)
    hist[key]=hist.get(key,0)+1
   sizes={}
   for v in hist.values():sizes[v]=sizes.get(v,0)+1
   print(f"{name}, k=1, mod {n}: distinct residue pairs={len(pairs)}; orbits={len(keys)}; orbit-size histogram={sizes}.")
   assert len(pairs)==16
 print("PASS: mod-16 and mod-32 congruence orbit partitions computed.")
 print("LIMIT: equal residues at these finite levels do not establish integral conjugacy; higher levels may still separate pairs.")
if __name__=="__main__":main()
