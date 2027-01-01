#!/usr/bin/env python3
"""AH.7.640-C15: exact comparison of rank-four arrangement vertices."""
from fractions import Fraction as Q
from itertools import combinations
from pathlib import Path
import runpy

ROOT=Path(__file__).resolve().parents[1]
models=runpy.run_path(str(ROOT/"verificadores/ah7583_c15_torus_edge_quotient.py"))["MODELS"]
H2=models["M2"][0]; H3=models["M3"][0]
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

def mv(A,v):return tuple(sum(A[i][j]*Q(v[j]) for j in range(4)) for i in range(4))
def canon(n,k):
 n=tuple(Q(x) for x in n); k=Q(k)
 if tuple(-x for x in n)<n:return tuple(-x for x in n),-k
 return n,k
def solve4(planes):
 M=[list(n)+[Q(k,2)] for n,k in planes]
 for c in range(4):
  pivot=next((r for r in range(c,4) if M[r][c]),None)
  if pivot is None:return None
  M[c],M[pivot]=M[pivot],M[c]
  z=M[c][c];M[c]=[x/z for x in M[c]]
  for r in range(4):
   if r!=c:
    z=M[r][c];M[r]=[M[r][j]-z*M[c][j] for j in range(5)]
 return tuple(M[i][4] for i in range(4))
def clipped_planes(normals):
 result=set()
 for raw in normals:
  n=tuple(Q(x) for x in raw)
  lo=sum(min(Q(0),x) for x in n);hi=sum(max(Q(0),x) for x in n)
  s=sum(abs(x) for x in n)
  for k in range(-2*int(s),2*int(s)+1):
   if 2*lo<=k<=2*hi:result.add(canon(n,k))
 return result
def inside_domain(x):
 z=mv(Pinv,x)
 return all(0<=v<=1 for v in z)
def vertex_data(planes):
 vertices=set()
 for four in combinations(sorted(planes),4):
  x=solve4(four)
  if x is not None and inside_domain(x):vertices.add(x)
 multiplicities={x:sum(sum(n[i]*x[i] for i in range(4))==Q(k,2) for n,k in planes) for x in vertices}
 return vertices,multiplicities
def main():
 axes=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
 trans_normals=tuple(mv(PTinv,n) for n in axes+tuple(tuple(r) for r in H2))
 std_normals=axes+tuple(tuple(r) for r in H3)
 boundary={canon(tuple(2*x for x in row),k) for row in Pinv for k in (0,2)}
 transported=clipped_planes(trans_normals)|boundary
 standard=clipped_planes(std_normals)|boundary
 vt,mt=vertex_data(transported);vs,ms=vertex_data(standard)
 common=vt&vs
 print("Transported arrangement hyperplanes incl. boundary:",len(transported))
 print("Standard M3 arrangement hyperplanes incl. boundary:",len(standard))
 print("Rank-four vertices transported:",len(vt))
 print("Rank-four vertices standard M3:",len(vs))
 print("Common rank-four vertices:",len(common))
 print("Transported-only vertices:",len(vt-vs))
 print("Standard-M3-only vertices:",len(vs-vt))
 print("Multiplicity histogram transported:",{m:list(mt.values()).count(m) for m in sorted(set(mt.values()))})
 print("Multiplicity histogram standard M3:",{m:list(ms.values()).count(m) for m in sorted(set(ms.values()))})
 assert vt != vs
 print("PASS: exact rank-four vertex sets differ in the adapted domain.")
 print("Scope: intersections of four independent hyperplanes from the specified finite scaffolds plus domain boundary; no full face-poset or global topology claim.")
if __name__=="__main__":main()
