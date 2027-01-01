#!/usr/bin/env python3
"""AH.7.666-C15: stability of excluded direction separation under cube isometries."""
from pathlib import Path
import runpy
from itertools import product,permutations
from collections import defaultdict

ROOT=Path(__file__).resolve().parents[1]
d=runpy.run_path(str(ROOT/"verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py"))
Q=d["Q"];Tp,Sp=d["Tp"],d["Sp"];vt,vs=d["vt"],d["vs"]
def direction(n):
 first=next(x for x in n if x)
 return tuple(x/first for x in n)
def excluded_normals(planes,vertices):
 out=set()
 for n,k in planes:
  if not any(sum(n[i]*x[i] for i in range(4))==Q(k,2) for x in vertices):
   out.add(tuple(Q(x) for x in n))
 return out
T=excluded_normals(Tp,vt);S=excluded_normals(Sp,vs)
def canon_set(normals):
 return {direction(n) for n in normals}
T0,S0=canon_set(T),canon_set(S)
assert len(T0)==5 and len(S0)==2 and not(T0&S0)
checked=0
for perm in permutations(range(4)):
 for signs in product((-1,1),repeat=4):
  def transform(n):
   return tuple(signs[i]*n[perm[i]] for i in range(4))
  t=canon_set({transform(n) for n in T})
  s=canon_set({transform(n) for n in S})
  assert len(t)==5 and len(s)==2
  assert not(t&s)
  checked+=1
print("signed coordinate permutations checked:",checked)
print("transported direction count preserved:",len(T0))
print("standard direction count preserved:",len(S0))
print("common directions before/after:",len(T0&S0),"/ 0 for every transform")
print("PASS: directional disjointness is stable under all 384 signed coordinate permutations.")
print("Scope: cube isometries represented by signed permutation matrices; not arbitrary affine or nonlinear domain changes.")
