#!/usr/bin/env python3
"""AH.7.819-C15: cross-model lifts preserving quadratic extension data."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file))
 m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
ah=load("ah751","ah7751_c15_liftable_pairing_isometries.py")
ext=load("ah757","ah7757_c15_finite_extension_factor_set.py")
V=ah.VEC;Z=list(product(range(2),repeat=4))
def xor(a,b):return tuple(x^y for x,y in zip(a,b))
def center_map(B,U,F):
 def C(z):
  t=z[:2];f=z[2:];bt=ah.mv(B,t);ff=ah.mv(F,f);uf=ah.mv(U,f)
  return (bt[0]^ff[0],bt[1]^ff[1],uf[0],uf[1])
 return C
def find_maps(src,dst,k):
 q1=ah.split_data(src,k);q2=ah.split_data(dst,k);out=[]
 for A,B in ah.ISO:
  for U in ah.GL2:
   for bits in product(range(2),repeat=4):
    F=((bits[0],bits[1]),(bits[2],bits[3]));C=center_map(B,U,F)
    if all(q2(ah.mv(A,u))==C(q1(u)) for u in V):
     out.append((A,B,U,F,C))
 return q1,q2,out
def verify_lift(q1,q2,A,C):
 def delta(ei,ej):
  return xor(ext.bilinear_f(q2,ah.mv(A,ei),ah.mv(A,ej)),C(ext.bilinear_f(q1,ei,ej)))
 E=[tuple(int(i==j) for i in range(3)) for j in range(3)]
 assert all(delta(e,e)==(0,0,0,0) for e in E)
 assert all(delta(E[i],E[j])==delta(E[j],E[i]) for i in range(3) for j in range(3))
 def h(u):
  z=(0,0,0,0)
  for i in range(3):
   for j in range(i+1,3):
    if u[i] and u[j]:z=xor(z,delta(E[i],E[j]))
  return z
 def Phi(x):
  u,z=x
  return ah.mv(A,u),xor(C(z),h(u))
 def mul(q,x,y):
  u,z=x;v,w=y
  return tuple((u[i]+v[i])%2 for i in range(3)),xor(xor(z,w),ext.bilinear_f(q,u,v))
 # Bilinear cocycle identity is checked on all 64 pairs in V.
 for u in V:
  for v in V:
   lhs=xor(ext.bilinear_f(q2,ah.mv(A,u),ah.mv(A,v)),C(ext.bilinear_f(q1,u,v)))
   rhs=xor(h(tuple((u[i]+v[i])%2 for i in range(3))),xor(h(u),h(v)))
   assert lhs==rhs
 # A and C are invertible, so Phi is bijective; the cocycle
 # identity above proves the homomorphism law on the full group.
 assert len({ah.mv(A,u) for u in V})==8
 assert len({C(z) for z in Z})==16
 return Phi
def main():
 for k in (1,2,3):
  q2,q3,maps=find_maps("M2","M3",k)
  assert len(maps)>0
  verified=0
  for A,B,U,F,C in maps:
   verify_lift(q2,q3,A,C);verified+=1
  print(f"k={k}: compatible cross-model (A,B,U,F) maps={len(maps)}; verified finite-group isomorphisms={verified}")
  print(f"  distinct (A,B) pairing isometries={len({(x[0],x[1]) for x in maps})}")
 print("PASS: every reported map preserves the quadratic extension data and lifts to an isomorphism of the 2^7-element class-two groups.")
 print("LIMIT: these are finite class-two quotient isomorphisms, not integral isomorphisms of N_v or the original C15 groups.")
if __name__=="__main__":main()
