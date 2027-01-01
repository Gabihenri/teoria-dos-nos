#!/usr/bin/env python3
"""AH.7.654-C15: resolve plane-node ambiguity after vertex fingerprints."""
from pathlib import Path
import runpy
from collections import Counter, defaultdict

ROOT=Path(__file__).resolve().parents[1]
base=runpy.run_path(str(ROOT/"verificadores/ah7640_c15_compare_rank4_vertices.py"))
Q=base["Q"];models=base["models"];mv=base["mv"];Pinv=base["Pinv"];PTinv=base["PTinv"]
clipped_planes=base["clipped_planes"];canon=base["canon"];vertex_data=base["vertex_data"]
H2,H3=models["M2"][0],models["M3"][0]
axes=tuple(tuple(int(i==j) for j in range(4)) for i in range(4))
tn=tuple(mv(PTinv,n) for n in axes+tuple(tuple(r) for r in H2))
sn=axes+tuple(tuple(r) for r in H3)
boundary={canon(tuple(2*x for x in row),k) for row in Pinv for k in (0,2)}
Tp=clipped_planes(tn)|boundary
Sp=clipped_planes(sn)|boundary
vt,mt=vertex_data(Tp);vs,ms=vertex_data(Sp)
common=vt&vs
assert len(common)==67

def incident(x,planes):
 return tuple(sorted(p for p in planes if sum(p[0][i]*x[i] for i in range(4))==Q(p[1],2)))
def bcount(x):
 z=mv(Pinv,x)
 return sum(v==0 or v==1 for v in z)
Tdeg={p:sum(p in incident(x,Tp) for x in vt) for p in Tp}
Sdeg={p:sum(p in incident(x,Sp) for x in vs) for p in Sp}
def fingerprint(x):
 ti=incident(x,Tp);si=incident(x,Sp)
 return (mt[x],ms[x],bcount(x),mt[x]-ms[x],
         tuple(sorted(Tdeg[p] for p in ti)),
         tuple(sorted(Sdeg[p] for p in si)))
fp=Counter(fingerprint(x) for x in common)
assert len(fp)==67 and all(n==1 for n in fp.values())

# Once every vertex node is fixed by its invariant color, a plane-node
# permutation is possible exactly when two same-family planes have the
# same neighborhood among the fixed common-vertex nodes.
def neighborhood(p, vertices):
 return tuple(sorted(x for x in vertices if p in incident(x, Tp if p in Tp else Sp)))
def family_report(planes):
 groups=defaultdict(list)
 for p in planes:
  groups[tuple(sorted(x for x in common if p in incident(x,planes)))].append(p)
 sizes=Counter(len(v) for v in groups.values())
 ambiguous=sum(n for n in sizes if n>1 for _ in range(sizes[n]))
 return groups,sizes,ambiguous
tg,th,ta=family_report(Tp)
sg,sh,sa=family_report(Sp)
print("Common vertices fixed by singleton invariant colors:",len(common))
print("Transported hyperplanes:",len(Tp))
print("Transported distinct neighborhoods:",len(tg))
print("Transported neighborhood class histogram:",dict(sorted(th.items())))
print("Transported hyperplanes in non-singleton classes:",ta)
print("Standard hyperplanes:",len(Sp))
print("Standard distinct neighborhoods:",len(sg))
print("Standard neighborhood class histogram:",dict(sorted(sh.items())))
print("Standard hyperplanes in non-singleton classes:",sa)
print("Residual plane-node permutations upper bound:",
      __import__("math").prod(__import__("math").factorial(len(v)) for v in tg.values())*
      __import__("math").prod(__import__("math").factorial(len(v)) for v in sg.values()))
assert sum(len(v) for v in tg.values())==len(Tp)
assert sum(len(v) for v in sg.values())==len(Sp)
print("PASS: plane-node neighborhood classes exhaust both colored families.")
print("Scope: residual permutations are those allowed by identical neighborhoods on the common-vertex set; this is not a full automorphism computation if vertices outside the common set or additional incidence data are relevant.")
