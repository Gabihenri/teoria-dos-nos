#!/usr/bin/env python3
"""AH.7.667-C15: invariance of strict separation margins under cube isometries."""
from pathlib import Path
import runpy
from itertools import product,permutations
from fractions import Fraction
from collections import Counter

ROOT=Path(__file__).resolve().parents[1]
d=runpy.run_path(str(ROOT/"verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py"))
Q=d["Q"];mv=d["mv"];P=d["base"]["P"]
Tp,Sp=d["Tp"],d["Sp"];vt,vs=d["vt"],d["vs"]
corners={mv(P,b) for b in product((0,1),repeat=4)}
def signed_values(plane,points):
 n,k=plane
 return [sum(n[i]*x[i] for i in range(4))-Q(k,2) for x in points]
def excluded(planes,vertices):
 out=[]
 for p in planes:
  if not any(v==0 for v in signed_values(p,vertices)):
   vals=signed_values(p,corners)
   assert max(vals)<0 or min(vals)>0
   out.append((p,"below" if max(vals)<0 else "above",min(abs(x) for x in vals)))
 return out
T=excluded(Tp,vt);S=excluded(Sp,vs)
def transform_point(x,perm,signs):
 return tuple((x[perm[i]] if signs[i]==1 else 1-x[perm[i]]) for i in range(4))
def transform_plane(p,perm,signs):
 n,k=p
 nn=tuple(signs[i]*n[perm[i]] for i in range(4))
 shift=sum(n[perm[i]] for i in range(4) if signs[i]==-1)
 kk=Q(k)+2*shift
 return nn,kk
checked=0
for perm in permutations(range(4)):
 for signs in product((-1,1),repeat=4):
  image_corners={transform_point(x,perm,signs) for x in corners}
  assert image_corners==corners
  for family,planes,vertices,baseline in (("transported",Tp,vt,T),("standard",Sp,vs,S)):
   transformed=[transform_plane(p,perm,signs) for p,_,_ in baseline]
   original_keys={(tuple(p[0]),Q(p[1])) for p,_,_ in baseline}
   transformed_excluded=[]
   for p in transformed:
    vals=signed_values(p,image_corners)
    assert max(vals)<0 or min(vals)>0
    transformed_excluded.append(("below" if max(vals)<0 else "above",min(abs(x) for x in vals)))
   assert Counter(x[0] for x in transformed_excluded)==Counter(x[1] for x in baseline)
   assert sorted(x[1] for x in transformed_excluded)==sorted(x[2] for x in baseline)
  checked+=1
print("signed cube isometries checked:",checked)
print("transported excluded planes:",len(T),"side histogram",dict(Counter(x[1] for x in T)))
print("standard excluded planes:",len(S),"side histogram",dict(Counter(x[1] for x in S)))
print("transported minimum margin:",min(x[2] for x in T))
print("standard minimum margin:",min(x[2] for x in S))
print("PASS: strict-separation sides and exact margin multisets are invariant under all 384 cube isometries.")
print("Scope: simultaneous isometries of the cube and its hyperplane families only.")
