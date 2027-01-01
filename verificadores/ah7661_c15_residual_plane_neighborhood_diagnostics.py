#!/usr/bin/env python3
"""AH.7.661-C15: diagnose residual plane-neighborhood classes after geometric deduplication."""
from pathlib import Path
import runpy
from collections import Counter,defaultdict

ROOT=Path(__file__).resolve().parents[1]
d=runpy.run_path(str(ROOT/"verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py"))
Tp,Sp=d["Tp"],d["Sp"];vt,vs=d["vt"],d["vs"]
Q=d["Q"];Pinv=d["Pinv"];canon=d["canon"]
boundary={canon(tuple(2*x for x in row),k) for row in Pinv for k in (0,2)}
def incident(x,p):
 return sum(p[0][i]*x[i] for i in range(4))==Q(p[1],2)
def analyze(label,planes,vertices):
 groups=defaultdict(list)
 for p in planes:
  nb=tuple(sorted(x for x in vertices if incident(x,p)))
  groups[nb].append(p)
 print(label,"planes:",len(planes),"vertices:",len(vertices))
 print(label,"neighborhood class-size histogram:",dict(sorted(Counter(map(len,groups.values())).items())))
 profiles=Counter()
 for nb,ps in groups.items():
  profiles[(len(ps),len(nb),sum(p in boundary for p in ps))]+=1
 print(label,"(class size, neighborhood cardinality, boundary-plane count) profile:",dict(sorted(profiles.items())))
 for nb,ps in groups.items():
  if len(ps)>1:
   print(label,"non-singleton class size:",len(ps))
   print(label,"shared neighborhood cardinality:",len(nb))
   print(label,"boundary members:",sum(p in boundary for p in ps))
   print(label,"all members boundary:",all(p in boundary for p in ps))
   print(label,"representative equations:",sorted(ps)[:4])
 return groups
tg=analyze("transported",Tp,vt)
sg=analyze("standard",Sp,vs)
assert sum(len(v) for v in tg.values())==len(Tp)
assert sum(len(v) for v in sg.values())==len(Sp)
assert all(len(nb)<=len(vt) for nb in tg)
assert all(len(nb)<=len(vs) for nb in sg)
print("PASS: every deduplicated plane is assigned to exactly one full-neighborhood class.")
print("Scope: diagnostic of finite vertex-incidence signatures only; equal neighborhoods do not imply equal geometric hyperplanes or an automorphism.")
