#!/usr/bin/env python3
"""AH.7.791-C15: classify S4 sections under conjugation by H=Hom(V,T)."""
import importlib.util
from pathlib import Path
from itertools import product
def load(stem,file):
 s=importlib.util.spec_from_file_location(stem,Path(__file__).with_name(file));m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
base=load("ah790","ah7790_c15_full_s4_coxeter_lifts.py")
ah=load("ah751","ah7751_c15_liftable_pairing_isometries.py")
ext=load("ah757","ah7757_c15_finite_extension_factor_set.py")
V=list(product(range(2),repeat=3))
perms=[(1,0,2,3),(0,2,1,3),(0,1,3,2)]
taus=list(product(range(2),repeat=6))
def twist(tau):
 def K(x):
  u,z=x
  a=sum(tau[2*i]*u[i] for i in range(3))%2
  b=sum(tau[2*i+1]*u[i] for i in range(3))%2
  return u,((z[0]+a)%2,(z[1]+b)%2,z[2],z[3])
 return K
def key(F):return tuple(F(x) for x in base.GEN)
def compose(F,G):return lambda x:F(G(x))
def ident(F):return base.identity(F)
def main():
 cases=[("M1",k) for k in range(1,9)]+[("M2",k) for k in range(2,9)]+[("M3",k) for k in range(2,9)]
 for name,k in cases:
  qs=base.data(name,k);qmod=ah.split_data(name,k)
  lifts=[]
  for p in perms:
   A,B=base.affine_pair(p);cand=ext.center_candidates(qmod,A,B);one=[]
   for U,F,_ in cand:
    for tau in taus:
     L=base.exact_lift(qs,A,B,U,F,tau)
     if ident(base.power(L,2)):one.append(L)
   lifts.append(one)
  s1,s2,s3=lifts
  sections=[]
  for x in s1:
   for y in s2:
    if not ident(base.power(base.compose(x,y),3)):continue
    for z in s3:
     if ident(base.power(base.compose(y,z),3)) and base.equal_maps(base.compose(x,z),base.compose(z,x)):
      sections.append((x,y,z))
  assert len(sections)==512,(name,k,len(sections))
  keys=[tuple(key(L) for L in sec) for sec in sections]
  index={v:i for i,v in enumerate(keys)}
  unseen=set(range(len(sections)));orbits=[]
  for i in range(len(sections)):
   if i not in unseen:continue
   sec=sections[i];orb=set()
   for tau in taus:
    K=twist(tau)
    conj=tuple(compose(compose(K,L),K) for L in sec)
    kk=tuple(key(L) for L in conj)
    assert kk in index,(name,k,"conjugate section missing")
    orb.add(index[kk])
   unseen-=orb;orbits.append(len(orb))
  assert not unseen
  hist={n:orbits.count(n) for n in sorted(set(orbits))}
  print(f"{name}, k={k}: sections=512; H-orbit count={len(orbits)}; orbit-size histogram={hist}.")
 print("PASS: H-conjugation action closes on all 512 sections in each of 21 cases.")
 print("LIMIT: conjugation by H only; the full integral kernel C0 and the original C15 are not classified.")
if __name__=="__main__":main()
