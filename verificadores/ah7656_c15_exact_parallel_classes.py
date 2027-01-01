#!/usr/bin/env python3
"""AH.7.656-C15: exact parallel classes and offsets of clipped hyperplanes."""
from pathlib import Path
import runpy
from collections import Counter,defaultdict
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7640_c15_compare_rank4_vertices.py"))
Q=base["Q"];models=base["models"];mv=base["mv"];Pinv=base["Pinv"];PTinv=base["PTinv"]
clipped_planes=base["clipped_planes"];canon=base["canon"]
H2,H3=models["M2"][0],models["M3"][0]
axes=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
tn=tuple(mv(PTinv,n) for n in axes+tuple(tuple(r) for r in H2))
sn=axes+tuple(tuple(r) for r in H3)
boundary={canon(tuple(2*x for x in row),k) for row in Pinv for k in (0,2)}
Tp=clipped_planes(tn)|boundary
Sp=clipped_planes(sn)|boundary

def direction(n):
 n=tuple(Q(x) for x in n)
 first=next(x for x in n if x)
 d=tuple(x/first for x in n)
 return d if next(x for x in d if x)>0 else tuple(-x for x in d)
def analyze(planes):
 groups=defaultdict(list)
 for n,k in planes:
  groups[direction(n)].append((n,k))
 sizes=Counter(len(v) for v in groups.values())
 rows=[]
 for d,items in groups.items():
  offsets=sorted(Q(k,2)/next(x for x in d if x) for n,k in items)
  rows.append((len(items),len(set(offsets))))
 return groups,sizes,Counter((len(v),len(set(Q(k,2)/next(x for x in direction(n) if x) for n,k in v))) for v in groups.values())
for name,planes in (("transported",Tp),("standard",Sp)):
 groups,sizes,profile=analyze(planes)
 print(name,"hyperplanes:",len(planes))
 print(name,"parallel direction classes:",len(groups))
 print(name,"class-size histogram:",dict(sorted(sizes.items())))
 print(name,"(class size, distinct offsets) profile:",dict(sorted(profile.items())))
 assert sum(len(v) for v in groups.values())==len(planes)
 assert all(len({(n,k) for n,k in v})==len(v) for v in groups.values())
print("PASS: exact unoriented parallel classes and offsets partition both hyperplane families.")
print("Scope: affine equation data in the chosen coordinates; not a combinatorial or topological automorphism classification.")
