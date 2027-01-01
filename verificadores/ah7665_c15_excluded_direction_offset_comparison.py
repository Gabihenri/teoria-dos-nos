#!/usr/bin/env python3
"""AH.7.665-C15: exact comparison of excluded parallel directions and offsets."""
from pathlib import Path
import runpy
from itertools import product
from collections import defaultdict,Counter

ROOT=Path(__file__).resolve().parents[1]
d=runpy.run_path(str(ROOT/"verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py"))
Q=d["Q"];P=d["base"]["P"];mv=d["mv"]
Tp,Sp=d["Tp"],d["Sp"];vt,vs=d["vt"],d["vs"]
corners={mv(P,b) for b in product((0,1),repeat=4)}
def direction(p):
 n,k=p
 first=next(x for x in n if x)
 return tuple(x/first for x in n)
def excluded_offsets(planes,vertices):
 out=defaultdict(set)
 for p in planes:
  n,k=p
  if not any(sum(n[i]*x[i] for i in range(4))==Q(k,2) for x in vertices):
   vals=[sum(n[i]*x[i] for i in range(4))-Q(k,2) for x in corners]
   assert max(vals)<0 or min(vals)>0
   out[direction(p)].add(Q(k,2))
 return out
t=excluded_offsets(Tp,vt);s=excluded_offsets(Sp,vs)
common=set(t)&set(s)
print("transported excluded directions:",len(t))
print("standard excluded directions:",len(s))
print("common oriented normalized directions:",len(common))
print("transported-only directions:",len(set(t)-set(s)))
print("standard-only directions:",len(set(s)-set(t)))
for n in sorted(common):
 print("common direction:",n)
 print("transported offsets:",sorted(t[n]))
 print("standard offsets:",sorted(s[n]))
 print("common offsets:",sorted(t[n]&s[n]))
 print("transported-only offsets:",sorted(t[n]-s[n]))
 print("standard-only offsets:",sorted(s[n]-t[n]))
print("offset-set equality on common directions:",sum(t[n]==s[n] for n in common),"/",len(common))
print("offset intersection cardinalities:",dict(sorted(Counter(len(t[n]&s[n]) for n in common).items())))
assert len(t)==5 and sum(map(len,t.values()))==38
assert len(s)==2 and sum(map(len,s.values()))==8
assert all(t[n] and s[n] for n in common)
print("PASS: exact rational comparison of direction and offset sets completed.")
print("Scope: excluded hyperplanes relative to the adapted cube; direction normalization is oriented by first nonzero normal coordinate.")
print("No claim of global arrangement or topological equivalence.")
