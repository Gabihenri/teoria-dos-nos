#!/usr/bin/env python3
"""AH.7.669-C15: metric versus projective invariants under rational shears."""
from pathlib import Path
import runpy, math
from fractions import Fraction as F
from itertools import product

ROOT=Path(__file__).resolve().parents[1]
d=runpy.run_path(str(ROOT/"verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py"))
Q=d["Q"];Tp,Sp=d["Tp"],d["Sp"];vt,vs=d["vt"],d["vs"]
def excluded_normals(planes,vertices):
 out=set()
 for n,k in planes:
  if not any(sum(n[i]*x[i] for i in range(4))==Q(k,2) for x in vertices):
   out.add(tuple(F(x) for x in n))
 return out
def canon(n):
 first=next(x for x in n if x)
 return tuple(x/first for x in n)
T={canon(n) for n in excluded_normals(Tp,vt)}
S={canon(n) for n in excluded_normals(Sp,vs)}
assert len(T)==5 and len(S)==2 and not(T&S)
def eye():return [[F(i==j) for j in range(4)] for i in range(4)]
def transpose(A):return [list(x) for x in zip(*A)]
def inverse(A):
 M=[row[:] + eye()[i] for i,row in enumerate(A)]
 for j in range(4):
  p=next(i for i in range(j,4) if M[i][j]);M[j],M[p]=M[p],M[j]
  z=M[j][j];M[j]=[x/z for x in M[j]]
  for i in range(4):
   if i!=j:
    z=M[i][j];M[i]=[M[i][k]-z*M[j][k] for k in range(8)]
 return [r[4:] for r in M]
def cov(n,B):return tuple(sum(B[i][j]*n[j] for j in range(4)) for i in range(4))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def cos2(a,b):return float(dot(a,b)**2/(dot(a,a)*dot(b,b)))
def min_angle(A,B):
 vals=[math.acos(min(1.0,math.sqrt(cos2(a,b)))) for a in A for b in B]
 return min(vals)
I=eye()
baseline=min_angle(T,S)
cases=[]
for i,j,k in ((0,1,1),(1,2,2),(2,3,3),(3,0,-2),(0,2,3),(1,3,-1)):
 A=eye();A[i][j]=F(k)
 B=transpose(inverse(A))
 t={canon(cov(n,B)) for n in T};s={canon(cov(n,B)) for n in S}
 assert len(t)==5 and len(s)==2 and not(t&s)
 angle=min_angle(t,s)
 cases.append((i,j,k,angle))
assert any(abs(x[3]-baseline)>1e-8 for x in cases)
print("baseline minimum Euclidean angle (radians):",format(baseline,".12g"))
for i,j,k,a in cases:
 print(f"shear E({i},{j}) coefficient {k}: minimum angle {a:.12g} radians")
print("projective direction counts preserved: 5 and 2")
print("directional disjointness preserved in all 6 exact rational shears")
print("PASS: at least one Euclidean angular separation changes under a non-orthogonal shear.")
print("Scope: angle is computed numerically from exact rational transformed normals; incidence and directional disjointness are exact.")
