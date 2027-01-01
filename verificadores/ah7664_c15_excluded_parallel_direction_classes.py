#!/usr/bin/env python3
"""AH.7.664-C15: parallel-direction structure of hyperplanes strictly outside the adapted cube."""
from pathlib import Path
import runpy
from itertools import product
from collections import Counter,defaultdict

ROOT=Path(__file__).resolve().parents[1]
d=runpy.run_path(str(ROOT/"verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py"))
base=d["base"];Q=d["Q"];P=base["P"];mv=d["mv"]
Tp,Sp=d["Tp"],d["Sp"];vt,vs=d["vt"],d["vs"]
corners={mv(P,b) for b in product((0,1),repeat=4)}
def signed_range(p):
 n,k=p
 vals=[sum(n[i]*x[i] for i in range(4))-Q(k,2) for x in corners]
 return min(vals),max(vals)
def direction(p):
 n,k=p
 first=next(x for x in n if x)
 return tuple(x/first for x in n)
def audit(label,planes,vertices):
 excluded=[p for p in planes if not any(sum(p[0][i]*x[i] for i in range(4))==Q(p[1],2) for x in vertices)]
 groups=defaultdict(list)
 for p in excluded:
  lo,hi=signed_range(p)
  side="below" if hi<0 else "above" if lo>0 else "not-separated"
  assert side!="not-separated"
  groups[direction(p)].append((p,side,lo,hi))
 sizes=Counter(len(v) for v in groups.values())
 print(label,"excluded hyperplanes:",len(excluded))
 print(label,"parallel direction classes:",len(groups))
 print(label,"parallel class-size histogram:",dict(sorted(sizes.items())))
 print(label,"direction classes with both sides occupied:",sum(len({x[1] for x in v})>1 for v in groups.values()))
 print(label,"side-count by direction:",dict(sorted(Counter((direction(p),side) for p in excluded for side in [next(x[1] for x in groups[direction(p)] if x[0]==p)]).values())))
 for n,items in sorted(groups.items()):
  sides=Counter(x[1] for x in items)
  if len(items)>1:
   print(label,"direction",n,"count",len(items),"sides",dict(sides),
         "offset range",min(Q(p[1],2) for p,_,_,_ in items),max(Q(p[1],2) for p,_,_,_ in items),
         "minimum separation margin",min(min(abs(lo),abs(hi)) for _,_,lo,hi in items))
 assert sum(sizes.values())==len(groups)
 return groups
tg=audit("transported",Tp,vt)
sg=audit("standard",Sp,vs)
assert sum(len(v) for v in tg.values())==38
assert sum(len(v) for v in sg.values())==8
print("PASS: excluded hyperplanes partition exactly into rational parallel-direction classes.")
print("Scope: finite excluded families relative to the adapted cube; no global arrangement equivalence claim.")
