#!/usr/bin/env python3
"""AH.7.636-C15: independent M3 enumeration inside P([0,1]^4)."""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))
H2,a2=base["MODELS"]["M2"]; H3,a3=base["MODELS"]["M3"]
rank=base["rref_rank"]; solve=base["line_solution"]; affine=base["affine"]; torus=base["torus_point"]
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

def mv(A,v):return tuple(sum(A[i][j]*v[j] for j in range(4)) for i in range(4))
def canonical_edge(p,q):return (p,q) if p<q else (q,p)

def families_for(H):
 dirs={tuple(int(i==j) for i in range(4)) for j in range(4)}
 dirs.update(tuple(row) for row in H)
 canon=lambda n:min(tuple(n),tuple(-v for v in n))
 dirs={canon(n) for n in dirs}
 out=[]
 for n in sorted(dirs):
  # Exact level range over P([0,1]^4), not the smaller standard cube.
  coeff=tuple(sum(Q(n[i])*P[i][j] for i in range(4)) for j in range(4))
  lo=sum(min(Q(0),x) for x in coeff)
  hi=sum(max(Q(0),x) for x in coeff)
  kmin=(2*lo).__floor__()
  kmax=(2*hi).__ceil__()
  out.append((n,range(kmin,kmax+1)))
 return out
def enumerate_in_parallelepiped(H):
 fam=families_for(H)
 planes=[(n,k) for n,ks in fam for k in ks]
 # Boundary hyperplanes of P([0,1]^4): row(P^-1).x = 0 or 1.
 planes += [(tuple(int(2*x) for x in row),k) for row in Pinv for k in (0,2)]
 edges=set()
 for chosen in combinations(fam,3):
  ns=[x[0] for x in chosen]
  if rank(ns)!=3:continue
  for ks in product(*(x[1] for x in chosen)):
   sol=solve(ns,ks)
   if sol is None:continue
   x,d=sol; lo=None;hi=None;valid=True
   for row in Pinv:
    xx=sum(row[i]*x[i] for i in range(4)); dd=sum(row[i]*d[i] for i in range(4))
    if dd==0:
     if not 0<=xx<=1:valid=False;break
    else:
     t0=-xx/dd;t1=(1-xx)/dd
     l,h=min(t0,t1),max(t0,t1)
     lo=l if lo is None else max(lo,l)
     hi=h if hi is None else min(hi,h)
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
    if p!=q and all(0<=z<=1 for z in mv(Pinv,p+())+mv(Pinv,q+())):
     edges.add(canonical_edge(p,q))
 return edges

def main():
 source=base["enumerate_cube_edges"](H2)
 transported={canonical_edge(mv(P,p),mv(P,q)) for p,q in source}
 adapted=enumerate_in_parallelepiped(H3)
 missing=transported-adapted;extra=adapted-transported
 print(f"M2 source cube segments: {len(source)}")
 print(f"Transported M2 segments in P-adapted domain: {len(transported)}")
 print(f"Independent M3 segments clipped to P-adapted domain: {len(adapted)}")
 print(f"Exact segment equality: {transported==adapted}")
 print(f"Missing transported segments: {len(missing)}; extra M3 segments: {len(extra)}")
 if missing:
  print("First missing:",sorted(missing)[:1])
 if extra:
  print("First extra:",sorted(extra)[:1])
 print("Exact non-equality of these two finite lifted segment lists:", transported != adapted)
 print("Interpretation: the standard M3 direction scaffold (coordinate axes plus rows of H3) is not the P-image of the M2 scaffold; the mismatch is a representation/arrangement-scaffold effect.")
 print("This is not evidence of non-equivalence of the affine torus systems or their global topological realizations.")
 print("Scope: exact lifted segments in the specified fundamental parallelepiped; no global torus face-poset or topological equivalence claim.")
 assert transported != adapted, "Unexpected equality: audit needs reassessment"

if __name__=="__main__":main()
