#!/usr/bin/env python3
"""AH.7.759-C15 — exact pairwise composition equations for lift choices."""
import importlib.util
from pathlib import Path
from itertools import product

spec=importlib.util.spec_from_file_location(
 "ah757",Path(__file__).with_name("ah7757_c15_finite_extension_factor_set.py"))
ah=importlib.util.module_from_spec(spec);spec.loader.exec_module(ah)
E=[tuple(int(i==j) for i in range(3)) for j in range(3)]
def xor(a,b): return tuple(x^y for x,y in zip(a,b))
def mm(A,B):
 return tuple(tuple(sum(A[i][r]*B[r][j] for r in range(len(B)))%2
                    for j in range(len(B[0]))) for i in range(len(A)))
def compose_data(x,y):
 A,C,h=x; D,E,j=y
 return mm(A,D), lambda z:C(E(z)), lambda u: xor(C(j(u)),h(ah.mv(D,u)))
def same_lift(x,y):
 A,C,h=x; B,D,j=y
 if A!=B:return False
 for u in ah.ah.VEC:
  if C((0,0,0,0))!=D((0,0,0,0)): return False
  if C((0,0,1,1))!=D((0,0,1,1)): return False
  if h(u)!=j(u): return False
 # C and D are linear maps on Z; test basis
 for z in ah.Z:
  if C(z)!=D(z): return False
 return True
def candidates(q,A,B):
 out=[]
 for U in ah.ah.GL2:
  for bits in product(range(2),repeat=4):
   F=((bits[0],bits[1]),(bits[2],bits[3]))
   def C(z,U=U,F=F,B=B):
    t=z[:2]; f=z[2:];bt=ah.mv(B,t);ff=ah.mv(F,f);uf=ah.mv(U,f)
    return (bt[0]^ff[0],bt[1]^ff[1],uf[0],uf[1])
   if not all(q(ah.mv(A,u))==C(q(u)) for u in ah.ah.VEC):continue
   def delta(u,v):
    return xor(ah.bilinear_f(q,ah.mv(A,u),ah.mv(A,v)),
               C(ah.bilinear_f(q,u,v)))
   if any(delta(e,e)!=(0,0,0,0) for e in E):continue
   if any(delta(ah.E[i],ah.E[j])!=delta(ah.E[j],ah.E[i])
          for i in range(3) for j in range(3)):continue
   def h(u):
    out=(0,0,0,0)
    for i in range(3):
     for j in range(i+1,3):
      if u[i] and u[j]:out=xor(out,delta(ah.E[i],ah.E[j]))
    return out
   out.append((A,C,h))
 return out
def main():
 for name in ah.ah.MODELS:
  for k in range(1,9):
   q=ah.ah.split_data(name,k); G=ah.ah.liftable(name,k)
   cand={g:candidates(q,*g) for g in G}
   assert all(cand[g] for g in G)
   failures=0; pairs=0
   for g in G:
    for h0 in G:
     gh=(mm(g[0],h0[0]),mm(g[1],h0[1]))
     pairs+=1; ok=False
     for x in cand[g]:
      for y in cand[h0]:
       z=compose_data(x,y)
       if any(same_lift(z,w) for w in cand[gh]):
        ok=True;break
      if ok:break
     if not ok:failures+=1
   print(f"{name}, k={k}: pairwise lift-compatible pairs={pairs-failures}/{pairs}; "
         f"pairwise obstructions={failures}")
 print("PASS: pairwise composition equations exhaustively evaluated.")
 print("Pairwise compatibility is necessary but not sufficient for one global section.")
if __name__=="__main__":main()
