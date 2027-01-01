#!/usr/bin/env python3
"""AH.7.670-C15: exact incidence invariance under rational affine maps."""
from pathlib import Path
import runpy
from fractions import Fraction as F

ROOT=Path(__file__).resolve().parents[1]
d=runpy.run_path(str(ROOT/"verificadores/ah7658_c15_geometric_hyperplane_dedup_audit.py"))
Q=d["Q"]; Tp,Sp=d["Tp"],d["Sp"]; vt,vs=d["vt"],d["vs"]

def eye():
    return [[F(i==j) for j in range(4)] for i in range(4)]
def transpose(A):
    return [list(x) for x in zip(*A)]
def inverse(A):
    M=[row[:] + eye()[i] for i,row in enumerate(A)]
    for j in range(4):
        p=next(i for i in range(j,4) if M[i][j])
        M[j],M[p]=M[p],M[j]
        z=M[j][j]; M[j]=[x/z for x in M[j]]
        for i in range(4):
            if i!=j:
                z=M[i][j]
                M[i]=[M[i][k]-z*M[j][k] for k in range(8)]
    return [r[4:] for r in M]
def matvec(A,x):
    return tuple(sum(A[i][j]*x[j] for j in range(4)) for i in range(4))
def add(a,b):
    return tuple(x+y for x,y in zip(a,b))
def dot(a,b):
    return sum(x*y for x,y in zip(a,b))
def incidences(planes,vertices):
    return {(i,j) for i,(n,k) in enumerate(planes)
                   for j,x in enumerate(vertices) if dot(n,x)==Q(k,2)}
def transform(planes,vertices,A,b):
    dual=transpose(inverse(A))
    outplanes=[]
    for n,k in planes:
        nn=matvec(dual,tuple(F(x) for x in n))
        kk=Q(k,2)+dot(nn,b)
        outplanes.append((nn,2*kk))
    outvertices=[add(matvec(A,tuple(F(x) for x in x0)),b) for x0 in vertices]
    return outplanes,outvertices

families=(("transported",Tp,vt),("standard",Sp,vs))
cases=[]
# Rational invertible affine maps: shears, non-unit diagonal scalings and translations.
for i,j,k in ((0,1,1),(1,2,2),(2,3,-3),(3,0,2),(0,2,-1),(1,3,3)):
    A=eye(); A[i][j]=F(k)
    cases.append((f"shear({i},{j},{k})",A,(F(0),F(0),F(0),F(0))))
for diag in ((2,1,1,1),(1,F(1,2),1,1),(1,1,3,1),(1,1,1,F(2,3))):
    A=eye()
    for i,v in enumerate(diag): A[i][i]=F(v)
    cases.append((f"scale{diag}",A,(F(0),F(0),F(0),F(0))))
for b in ((F(1,2),F(-2,3),F(3,5),F(-1,4)),(F(2),F(-1),F(0),F(3))):
    cases.append((f"translation{b}",eye(),b))

baseline={}
for name,planes,vertices in families:
    baseline[name]=incidences(planes,vertices)
    assert baseline[name]

for cname,A,b in cases:
    assert len(inverse(A))==4
    for name,planes,vertices in families:
        transformed=transform(planes,vertices,A,b)
        after=incidences(*transformed)
        assert after==baseline[name],(cname,name,len(baseline[name]),len(after))
print("affine transformations checked:",len(cases))
for name,planes,vertices in families:
    print(name,"planes:",len(planes),"vertices:",len(vertices),
          "incidences preserved:",len(baseline[name]))
print("PASS: exact incidence relation preserved for both arrangements under every tested rational affine bijection.")
print("Scope: simultaneous transformation of points, hyperplanes and ambient domain; no claim that a fixed-domain clipped arrangement is unchanged.")
