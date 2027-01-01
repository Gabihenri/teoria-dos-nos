#!/usr/bin/env python3
"""AH.7.757-C15 — finite class-two extension and canonical lift defects."""
import importlib.util
from pathlib import Path
from itertools import product

spec=importlib.util.spec_from_file_location(
 "ah751",Path(__file__).with_name("ah7751_c15_liftable_pairing_isometries.py"))
ah=importlib.util.module_from_spec(spec);spec.loader.exec_module(ah)
V=list(product(range(2),repeat=3)); Z=list(product(range(2),repeat=4))
def xor(a,b): return tuple(x^y for x,y in zip(a,b))
def addv(a,b): return xor(a,b)
def mv(A,x): return ah.mv(A,x)
def mm(A,B):
 return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(len(B)))%2
                    for j in range(len(B[0]))) for i in range(len(A)))
def split_q(name,k):
 return ah.split_data(name,k)
def beta(u,v): return ah.beta(u,v)
def bilinear_f(q,u,v):
 out=(0,0,0,0)
 for i in range(3):
  if u[i] and v[i]: out=xor(out,q(tuple(int(j==i) for j in range(3))))
 for i in range(3):
  for j in range(i+1,3):
   if u[i] and v[j]:
    out=xor(out,beta(tuple(int(r==i) for r in range(3)),
                     tuple(int(r==j) for r in range(3)))+(0,0))
 return out
def center_candidates(q,A,B):
 out=[]
 for U in ah.GL2:
  for bits in product(range(2),repeat=4):
   F=((bits[0],bits[1]),(bits[2],bits[3]))
   def C(z):
    t=z[:2]; f=z[2:]
    bt=mv(B,t); ff=mv(F,f); uf=mv(U,f)
    return (bt[0]^ff[0],bt[1]^ff[1],uf[0],uf[1])
   if all(q(mv(A,u))==C(q(u)) for u in V):
    out.append((U,F,C))
 return out
def make_lift(q,A,C):
 # f(Au,Av)+C f(u,v) is the coboundary of h.
 def delta(ei,ej):
  return xor(bilinear_f(q,mv(A,ei),mv(A,ej)),C(bilinear_f(q,ei,ej)))
 def h(u):
  out=(0,0,0,0)
  for i in range(3):
   if u[i]: out=xor(out,C(q(tuple(int(r==i) for r in range(3)))))
  for i in range(3):
   for j in range(i+1,3):
    if u[i] and u[j]: out=xor(out,delta(tuple(int(r==i) for r in range(3)),tuple(int(r==j) for r in range(3))))
  return out
 def lift(x):
  u,z=x
  return (mv(A,u),xor(C(z),h(u)))
 return lift
def compose(f,g):
 return lambda x:f(g(x))
def main():
 for name in ah.MODELS:
  for k in range(1,9):
   q=split_q(name,k); G=ah.liftable(name,k)
   chosen={}
   for A,B in G:
    cs=center_candidates(q,A,B)
    assert cs,(name,k,"missing center map")
    chosen[(A,B)]=make_lift(q,A,cs[0][2])
   # Every chosen map is an automorphism of the finite class-two group:
   # test preservation of the explicit multiplication on all 128^2 pairs.
   def mul_group(x,y):
    u,z=x;v,w=y
    return (addv(u,v),xor(xor(z,w),bilinear_f(q,u,v)))
   elems=[(u,z) for u in V for z in Z]
   for key,L in chosen.items():
    for x in elems:
     for y in elems:
      assert L(mul_group(x,y))==mul_group(L(x),L(y)),(name,k,key,x,y)
   # Canonical lifts define a factor set. Count nontrivial defects.
   nontrivial=0; total=0
   for g in G:
    for h0 in G:
     gh=(mm(g[0],h0[0]),mm(g[1],h0[1]))
     fg=chosen[g]; fh=chosen[h0]; fgh=chosen[gh]
     comp=compose(compose(fg,fh),None) if False else compose(fg,fh)
     # defect is identity on V and T; test whether it is identity on all elements.
     if any(comp(x)!=fgh(x) for x in elems): nontrivial+=1
     total+=1
   print(f"{name}, k={k}: |G|={len(G)}; individual lifts verified; "
         f"nontrivial canonical factor-set pairs={nontrivial}/{total}")
 print("PASS: all canonical lifts preserve the finite class-two presentation.")
 print("The factor-set is computed for a chosen section; nontrivial defects")
 print("do not by themselves prove non-splitting, since another section may differ.")
 print("This finite quotient does not settle the integral Aut(N_v) extension.")
if __name__=="__main__":main()
