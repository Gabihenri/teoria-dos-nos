#!/usr/bin/env python3
"""AH.7.758-C15 — cochain criterion for lifting finite quotient automorphisms."""
import importlib.util
from pathlib import Path
from itertools import product

spec=importlib.util.spec_from_file_location(
 "ah757",Path(__file__).with_name("ah7757_c15_finite_extension_factor_set.py"))
ah=importlib.util.module_from_spec(spec);spec.loader.exec_module(ah)
E=[tuple(int(i==j) for i in range(3)) for j in range(3)]
def add(a,b): return tuple(x^y for x,y in zip(a,b))
def main():
 for name in ah.ah.MODELS:
  for k in range(1,9):
   q=ah.ah.split_data(name,k); G=ah.ah.liftable(name,k)
   candidates=0
   for A,B in G:
    cs=ah.center_candidates(q,A,B)
    assert cs
    for U,F,C in cs:
     # Delta(u,v)=f(Au,Av)+C f(u,v) must be a symmetric
     # bilinear coboundary with zero diagonal.
     def delta(u,v):
      return add(ah.bilinear_f(q,ah.mv(A,u),ah.mv(A,v)),
                 C(ah.bilinear_f(q,u,v)))
     for e in E:
      assert delta(e,e)==(0,0,0,0),(name,k,A,B,U,F,e,"diagonal obstruction")
     for i in range(3):
      for j in range(3):
       assert delta(E[i],E[j])==delta(E[j],E[i]),(name,k,A,B,U,F,i,j,"symmetry obstruction")
     def h(u):
      out=(0,0,0,0)
      for i in range(3):
       for j in range(i+1,3):
        if u[i] and u[j]: out=add(out,delta(E[i],E[j]))
      return out
     # Check the coboundary identity on all 8x8 pairs.
     for u in ah.ah.VEC:
      for v in ah.ah.VEC:
       lhs=add(add(h(u),h(v)),h(add(u,v)))
       assert lhs==delta(u,v),(name,k,A,B,U,F,u,v,"coboundary failure")
     candidates+=1
   print(f"{name}, k={k}: {len(G)} quotient elements; "
         f"{candidates} compatible central maps; coboundary identities verified")
 print("PASS: every enumerated compatible central map admits an explicit cochain lift.")
 print("This is an existence criterion for individual automorphisms, not a section.")
if __name__=="__main__":main()
