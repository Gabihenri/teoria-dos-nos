#!/usr/bin/env python3
"""AH.7.637-C15: exact enumeration with the P-transported M2 hyperplane scaffold."""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))
H2,a2=base["MODELS"]["M2"]
rank=base["rref_rank"]; solve=base["line_solution"]
P=((1,0,0,1),(-3,1,-2,0),(-3,0,-1,-2),(0,0,0,1))
P=tuple(tuple(Q(x) for x in row) for row in P)

def inverse(A):
 M=[list(A[i])+[Q(int(i==j)) for j in range(4)] for i in range(4)]
 for c in range(4):
  pivot=next(r for r in range(c,4) if M[r][c])
  M[c],M[pivot]=M[pivot],M[c]
  z=M[c][c];M[c]=[x/z for x in M[c]]
  for r in range(4):
   if r!=c:
    z=M[r][c];M[r]=[M[r][j]-z*M[c][j] for j in range(8)]
 return tuple(tuple(row[4:]) for row in M)
Pinv=inverse(P)
PTinv=tuple(tuple(Pinv[j][i] for j in range(4)) for i in range(4))

def mv(A,v):return tuple(sum(A[i][j]*v[j] for j in range(4)) for i in range(4))
def canon(n):return min(tuple(n),tuple(-x for x in n))
def edge(p,q):return (p,q) if p<q else (q,p)

def source_families(H):
 dirs={canon(tuple(int(i==j) for i in range(4))) for j in range(4)}
 dirs.update(canon(tuple(row)) for row in H)
 return [(n,range(-2*sum(abs(x) for x in n),2*sum(abs(x) for x in n)+1)) for n in sorted(dirs)]

def transported_families(H):
 out={}
 for n,levels in source_families(H):
  m=mv(PTinv,n)
  cm=canon(m)
  out[cm]=levels
 return sorted(out.items())

def enumerate_domain(fam):
 planes=[(n,k) for n,ks in fam for k in ks]
 planes += [(tuple(int(2*x) for x in row),k) for row in Pinv for k in (0,2)]
 edges=set()
 for chosen in combinations(fam,3):
  ns=[x[0] for x in chosen]
  if rank(ns)!=3:continue
  for ks in product(*(x[1] for x in chosen)):
   sol=solve(ns,ks)
   if sol is None:continue
   x,d=sol;lo=None;hi=None;valid=True
   for row in Pinv:
    xx=sum(row[i]*x[i] for i in range(4));dd=sum(row[i]*d[i] for i in range(4))
    if dd==0:
     if not 0<=xx<=1:valid=False;break
    else:
     t0=-xx/dd;t1=(1-xx)/dd;l,h=min(t0,t1),max(t0,t1)
     lo=l if lo is None else max(lo,l);hi=h if hi is None else min(hi,h)
   if not valid or lo is None or hi is None or lo>=hi:continue
   cuts=set()
   for n,k in planes:
    den=sum(n[i]*d[i] for i in range(4))
    if den:
     num=Q(k,2)-sum(n[i]*x[i] for i in range(4))
     cuts.add(num/den)
   ts=sorted(t for t in cuts if lo<=t<=hi)
   for t,u in zip(ts,ts[1:]):
    if t>=u:continue
    p=tuple(x[i]+t*d[i] for i in range(4));q=tuple(x[i]+u*d[i] for i in range(4))
    if p!=q:edges.add(edge(p,q))
 return edges

def main():
 source=base["enumerate_cube_edges"](H2)
 transported={edge(mv(P,p),mv(P,q)) for p,q in source}
 fam=transported_families(H2)
 adapted=enumerate_domain(fam)
 print("P determinant:",-1)
 print("P^-T is integral:",all(x.denominator==1 for row in PTinv for x in row))
 print("Transported normal families:",len(fam))
 print("M2 source segments:",len(source))
 print("Segments transported by P:",len(transported))
 print("Independent enumeration using P^-T-transformed M2 scaffold:",len(adapted))
 print("Exact equality:",transported==adapted)
 print("Missing:",len(transported-adapted),"Extra:",len(adapted-transported))
 assert transported==adapted, "Transported scaffold enumeration does not reproduce exact P-image"
 print("PASS: exact segment equality for the transported finite hyperplane scaffold.")
 print("Scope: finite lifted 1-strata in P([0,1]^4); no global torus face-poset or topological equivalence claim.")

if __name__=="__main__":main()
