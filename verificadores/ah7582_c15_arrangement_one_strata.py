#!/usr/bin/env python3
"""AH.7.582-C15: exact one-dimensional strata of the periodic arrangement."""
from fractions import Fraction as Q
from itertools import combinations, product

MODELS = {
 "M1": (((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),(0,0,1,0)),
 "M2": (((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),(0,1,0,0)),
 "M3": (((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),(0,1,0,0)),
}

def rref(rows):
 a=[[Q(v) for v in r] for r in rows]; piv=[]; i=0
 for j in range(4):
  p=next((k for k in range(i,len(a)) if a[k][j]),None)
  if p is None: continue
  a[i],a[p]=a[p],a[i]; q=a[i][j]; a[i]=[v/q for v in a[i]]
  for k in range(len(a)):
   if k!=i:
    q=a[k][j]; a[k]=[a[k][z]-q*a[i][z] for z in range(4)]
  piv.append(j); i+=1
  if i==len(a): break
 return a,piv

def solve_line(ns,ks):
 a,piv=rref(ns)
 if len(piv)!=3:return None
 free=next(j for j in range(4) if j not in piv)
 # solve A x = k/2 using same row operations on augmented matrix
 m=[[Q(v) for v in ns[i]]+[Q(ks[i],2)] for i in range(3)]
 row=0
 for j in range(4):
  p=next((k for k in range(row,3) if m[k][j]),None)
  if p is None:continue
  m[row],m[p]=m[p],m[row]; q=m[row][j];m[row]=[v/q for v in m[row]]
  for k in range(3):
   if k!=row:
    q=m[k][j];m[k]=[m[k][z]-q*m[row][z] for z in range(5)]
  row+=1
 x0=[Q(0)]*4; d=[Q(0)]*4; d[free]=Q(1)
 for r,j in enumerate(piv):
  x0[j]=m[r][4]; d[j]=-m[r][free]
 return tuple(x0),tuple(d)

def canon(v): 
 v=tuple(v); w=tuple(-x for x in v); return min(v,w)

def main():
 for name,(H,a) in MODELS.items():
  dirs={canon(tuple(int(i==j) for i in range(4))) for j in range(4)}
  dirs.update(canon(row) for row in H)
  fam=[]
  for n in sorted(dirs):
   s=sum(abs(v) for v in n); fam.append((n,range(-2*s,2*s+1)))
  # all arrangement hyperplanes, including cube boundary planes x_i=0,1
  planes=[(n,k) for n,ks in fam for k in ks]
  planes += [(tuple(int(i==j) for i in range(4)),k) for j in range(4) for k in (0,2)]
  vertices=set(); edges=set(); line_count=0
  for selected in combinations(fam,3):
   ns=[z[0] for z in selected]
   if len(rref(ns)[1])!=3: continue
   for ks in product(*(z[1] for z in selected)):
    line=solve_line(ns,ks)
    if line is None:continue
    x0,d=line
    if not any(d):continue
    cuts=set()
    for n,k in planes:
     den=sum(n[i]*d[i] for i in range(4))
     num=Q(k,2)-sum(n[i]*x0[i] for i in range(4))
     if den: cuts.add(num/den)
     elif num: pass
    # Intersect line with closed fundamental cube to determine parameter interval.
    lo=None; hi=None; valid=True
    for i in range(4):
     if d[i]==0:
      if not 0<=x0[i]<=1: valid=False;break
     else:
      t0=(0-x0[i])/d[i]; t1=(1-x0[i])/d[i]
      l,h=min(t0,t1),max(t0,t1)
      lo=l if lo is None else max(lo,l); hi=h if hi is None else min(hi,h)
    if not valid or lo is None or hi is None or lo>=hi:continue
    ts=sorted(t for t in cuts if lo<=t<=hi)
    if len(ts)<2:continue
    line_count+=1
    for t,u in zip(ts,ts[1:]):
     if t==u:continue
     p=tuple(x0[i]+t*d[i] for i in range(4))
     q=tuple(x0[i]+u*d[i] for i in range(4))
     if all(0<=z<=1 for z in p+q):
      vertices.update((p,q))
      edges.add(tuple(sorted((p,q))))
  print(f"{name}: {len(edges)} distinct closed 1-strata in cube; {len(vertices)} endpoints; {line_count} line descriptions.")
  assert edges and vertices
 print("PASS: exact rational 1-stratum enumeration completed.")
 print("Caution: cube-boundary pieces are not yet glued in the torus; counts are not torus edge counts.")
 print("No higher-dimensional face poset or chain complex is claimed.")

if __name__=="__main__": main()
