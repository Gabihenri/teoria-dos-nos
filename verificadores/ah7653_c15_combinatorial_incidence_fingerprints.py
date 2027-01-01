#!/usr/bin/env python3
"""AH.7.653-C15: combinatorial incidence fingerprints of the 67 common vertices."""
from pathlib import Path
import runpy
from collections import Counter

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
# Plane-node degrees in each vertex-hyperplane incidence graph.
Tdeg={p:sum(p in incident(x,Tp) for x in vt) for p in Tp}
Sdeg={p:sum(p in incident(x,Sp) for x in vs) for p in Sp}
def fingerprint(x):
 ti=incident(x,Tp);si=incident(x,Sp)
 return (mt[x],ms[x],bcount(x),mt[x]-ms[x],
         tuple(sorted(Tdeg[p] for p in ti)),
         tuple(sorted(Sdeg[p] for p in si)))
hist=Counter(fingerprint(x) for x in common)
unique=sum(n==1 for n in hist.values())
print("Common vertices:",len(common))
print("Distinct exact incidence fingerprints:",len(hist))
print("Singleton fingerprints:",unique)
print("Fingerprint multiplicity histogram:",dict(sorted(Counter(hist.values()).items())))
print("Max fingerprint class size:",max(hist.values()))
print("Distinct transported plane-degree values:",sorted(set(Tdeg.values())))
print("Distinct standard plane-degree values:",sorted(set(Sdeg.values())))
# Check that every vertex is represented and incidence data are internally consistent.
assert sum(hist.values())==67
assert all(len(incident(x,Tp))==mt[x] for x in common)
assert all(len(incident(x,Sp))==ms[x] for x in common)
assert all(0<=bcount(x)<=4 for x in common)
print("PASS: exact two-sided vertex-hyperplane incidence fingerprints computed and cross-checked.")
print("Scope: combinatorial invariants of the specified finite incidence structures; fingerprint classes are not asserted to be full automorphism orbits.")
