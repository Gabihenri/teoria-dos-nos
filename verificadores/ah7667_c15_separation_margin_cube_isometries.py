#!/usr/bin/env python3
"""AH.7.667-C15: invariance of strict separation margins under adapted-cube isometries."""
from pathlib import Path
import runpy
from itertools import product,permutations
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]
d=runpy.run_path(str(ROOT/"verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py"))
Q=d["Q"];P=d["base"]["P"]
Tp,Sp=d["Tp"],d["Sp"];vt,vs=d["vt"],d["vs"]
unit_corners=list(product((0,1),repeat=4))
def y_normal(n):
 return tuple(sum(P[i][j]*n[i] for i in range(4)) for j in range(4))
def values_y(ny,c):
 return [sum(ny[i]*Q(y[i]) for i in range(4))-c for y in unit_corners]
def excluded(planes,vertices):
 out=[]
 for n,k in planes:
  if not any(sum(n[i]*x[i] for i in range(4))==Q(k,2) for x in vertices):
   ny=y_normal(n);vals=values_y(ny,Q(k,2))
   assert max(vals)<0 or min(vals)>0
   out.append((ny,Q(k,2),"below" if max(vals)<0 else "above",min(abs(x) for x in vals)))
 return out
T=excluded(Tp,vt);S=excluded(Sp,vs)
def transform_normal(ny,perm,signs):
 return tuple(signs[i]*ny[perm[i]] for i in range(4))
def transform_plane(item,perm,signs):
 ny,c,_,_=item
 nn=transform_normal(ny,perm,signs)
 shift=sum(nn[i] for i in range(4) if signs[i]==-1)
 return nn,c+shift
checked=0
for perm in permutations(range(4)):
 for signs in product((-1,1),repeat=4):
  for baseline in (T,S):
   transformed=[transform_plane(p,perm,signs) for p in baseline]
   transformed_data=[]
   for ny,c in transformed:
    vals=values_y(ny,c)
    assert max(vals)<0 or min(vals)>0
    transformed_data.append(("below" if max(vals)<0 else "above",min(abs(x) for x in vals)))
   assert Counter(x[0] for x in transformed_data)==Counter(x[2] for x in baseline)
   assert sorted(x[1] for x in transformed_data)==sorted(x[3] for x in baseline)
  checked+=1
print("signed isometries of adapted parameter cube checked:",checked)
print("transported excluded planes:",len(T),"side histogram",dict(Counter(x[2] for x in T)))
print("standard excluded planes:",len(S),"side histogram",dict(Counter(x[2] for x in S)))
print("transported minimum exact margin:",min(x[3] for x in T))
print("standard minimum exact margin:",min(x[3] for x in S))
print("PASS: strict-separation sides and exact margin multisets are invariant under all 384 adapted-cube isometries.")
print("Scope: simultaneous signed-permutation isometries of the adapted parameter cube and its hyperplane families only.")
