#!/usr/bin/env python3
"""AH.7.639-C15: exact comparison of clipped affine hyperplane levels."""
from fractions import Fraction as Q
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
def canon_plane(n,k):
 n=tuple(Q(x) for x in n); neg=tuple(-x for x in n)
 if neg<n:return neg,-k
 return n,k
def axes():
 return tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
def clipped_planes(normals):
 result=set()
 for raw in normals:
  n=tuple(Q(x) for x in raw)
  lo=sum(min(Q(0),x) for x in n)
  hi=sum(max(Q(0),x) for x in n)
  s=sum(abs(x) for x in n)
  # Retain only enumerator levels that intersect P([0,1]^4).
  for k in range(-2*int(s),2*int(s)+1):
   if 2*lo<=k<=2*hi:
    result.add(canon_plane(n,k))
 return result

def main():
 source_normals=axes()+tuple(tuple(r) for r in H2)
 standard_normals=axes()+tuple(tuple(r) for r in H3)
 transported_normals=tuple(mv(PTinv,n) for n in source_normals)
 transported=clipped_planes(transported_normals)
 standard=clipped_planes(standard_normals)
 common=transported&standard
 only_t=transported-standard
 only_s=standard-transported
 print("Transported clipped hyperplanes:",len(transported))
 print("Standard M3 clipped hyperplanes:",len(standard))
 print("Common hyperplanes:",len(common))
 print("Transported-only hyperplanes:",len(only_t))
 print("Standard-M3-only hyperplanes:",len(only_s))
 print("Distinct normals in transported/standard:",len({n for n,k in transported}),len({n for n,k in standard}))
 print("Common hyperplane examples:",sorted(common)[:8])
 assert len(transported)>0 and len(standard)>0
 assert transported != standard
 assert len({n for n,k in transported})==6
 assert len({n for n,k in standard})==6
 print("PASS: exact clipped affine hyperplane sets are distinct.")
 print("Interpretation: the mismatch persists at the level of affine hyperplanes, not only unoriented directions.")
 print("Scope: hyperplanes from the finite AH.583 direction/level scaffold intersecting P([0,1]^4); no face-poset or global topological claim.")
if __name__=="__main__":main()
