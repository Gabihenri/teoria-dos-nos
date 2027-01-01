#!/usr/bin/env python3
"""AH.7.668-C15: directional separation under rational unimodular shears."""
from pathlib import Path
import runpy
from fractions import Fraction as F
from itertools import combinations,product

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
def eye():
 return [[F(i==j) for j in range(4)] for i in range(4)]
def mul(A,B):
 return [[sum(A[i][k]*B[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
def inverse(A):
 M=[row[:] + eye()[i] for i,row in enumerate(A)]
 for j in range(4):
  pivot=next(i for i in range(j,4) if M[i][j])
  M[j],M[pivot]=M[pivot],M[j]
  z=M[j][j];M[j]=[x/z for x in M[j]]
  for i in range(4):
   if i!=j:
    z=M[i][j]
    M[i]=[M[i][k]-z*M[j][k] for k in range(8)]
 return [row[4:] for row in M]
def transpose(A):return [list(x) for x in zip(*A)]
def covector(n,B):
 return tuple(sum(B[i][j]*n[j] for j in range(4)) for i in range(4))
def transform_set(D,B):return {canon(covector(n,B)) for n in D}
shears=[]
for i in range(4):
 for j in range(4):
  if i!=j:
   for k in (-3,-2,-1,1,2,3):
    A=eye();A[i][j]=F(k);shears.append(A)
matrices=list(shears)
for A,B in combinations(shears,2):
 matrices.extend((mul(A,B),mul(B,A)))
checked=0
for A in matrices:
 B=transpose(inverse(A)) # covectors transform by A^{-T}
 t=transform_set(T,B);s=transform_set(S,B)
 assert len(t)==5 and len(s)==2 and not(t&s)
 checked+=1
print("rational unimodular shear matrices checked:",checked)
print("single elementary shears:",len(shears))
print("transported directions:",len(T),"standard directions:",len(S))
print("common directions before:",len(T&S))
print("PASS: directional disjointness and cardinalities preserved under all tested GL(4,Z) shears and ordered pair compositions.")
print("Scope: finite exact test family; general GL(4,Q) invariance follows algebraically from invertibility, not from finite enumeration.")
