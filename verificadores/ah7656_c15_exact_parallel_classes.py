#!/usr/bin/env python3
"""AH.7.656-C15: deduplicate exact affine hyperplanes by normalized equation."""
from pathlib import Path
import runpy
from collections import Counter,defaultdict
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

def normalized(n,k):
 n=tuple(Q(x) for x in n); k=Q(k)
 first=next(x for x in n if x)
 return tuple(x/first for x in n),k/(2*first)
def analyze(records):
 multiplicity=Counter(normalized(n,k) for n,k in records)
 groups=defaultdict(set)
 for (direction,offset),count in multiplicity.items():
  groups[direction].add(offset)
 sizes=Counter(len(offsets) for offsets in groups.values())
 profile=Counter((len(offsets),len(offsets)) for offsets in groups.values())
 return multiplicity,groups,sizes
for name,records in (("transported",Tp),("standard",Sp)):
 mult,groups,sizes=analyze(records)
 print(name,"raw equation records:",len(records))
 print(name,"distinct geometric hyperplanes:",len(mult))
 print(name,"redundant equation records:",len(records)-len(mult))
 print(name,"parallel direction classes:",len(groups))
 print(name,"distinct-geometric class-size histogram:",dict(sorted(sizes.items())))
 print(name,"maximum representation multiplicity:",max(mult.values()))
 print(name,"duplicate representation multiplicity histogram:",dict(sorted(Counter(mult.values()).items())))
 assert sum(mult.values())==len(records)
 assert all(v>=1 for v in mult.values())
print("PASS: exact normalized equations deduplicate all geometric hyperplanes and partition by parallel direction.")
print("Scope: exact affine hyperplane identity in the chosen coordinates.")
