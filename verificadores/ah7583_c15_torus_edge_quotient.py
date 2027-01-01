#!/usr/bin/env python3
"""AH.7.583-C15: quotient 1-strata by Z^4 and test affine invariance."""
from fractions import Fraction as Q
from itertools import combinations, product

MODELS = {
 "M1": (((-1,0,0,0),(0,-1,0,0),(2,0,1,0),(0,6,0,1)),(0,0,1,0)),
 "M2": (((-1,0,0,0),(0,1,0,2),(3,0,1,0),(0,0,0,-1)),(0,1,0,0)),
 "M3": (((-1,0,0,0),(0,1,0,2),(3,0,1,1),(0,0,0,-1)),(0,1,0,0)),
}

def rref_rank(rows):
 a=[[Q(v) for v in r] for r in rows]; i=0
 for j in range(4):
  p=next((k for k in range(i,len(a)) if a[k][j]),None)
  if p is None: continue
  a[i],a[p]=a[p],a[i]; q=a[i][j]; a[i]=[v/q for v in a[i]]
  for k in range(len(a)):
   if k!=i:
    q=a[k][j]; a[k]=[a[k][z]-q*a[i][z] for z in range(4)]
  i+=1
  if i==len(a):break
 return i

def line_solution(ns,ks):
 m=[[Q(v) for v in ns[i]]+[Q(ks[i],2)] for i in range(3)]
 piv=[]; row=0
 for j in range(4):
  p=next((k for k in range(row,3) if m[k][j]),None)
  if p is None:continue
  m[row],m[p]=m[p],m[row];q=m[row][j];m[row]=[v/q for v in m[row]]
  for k in range(3):
   if k!=row:
    q=m[k][j];m[k]=[m[k][z]-q*m[row][z] for z in range(5)]
  piv.append(j);row+=1
 if len(piv)!=3:return None
 free=next(j for j in range(4) if j not in piv)
 x=[Q(0)]*4;d=[Q(0)]*4;d[free]=Q(1)
 for r,j in enumerate(piv):x[j]=m[r][4];d[j]=-m[r][free]
 return tuple(x),tuple(d)

def mod1(x):return x-x.numerator//x.denominator

def torus_point(p):return tuple(mod1(v) for v in p)

def edge_key(p,q):
 # Translation-invariant oriented displacement, with endpoint order canonicalized.
 u,v=torus_point(p),torus_point(q)
 d=tuple(q[i]-p[i] for i in range(4))
 forward=(u,v,d); backward=(v,u,tuple(-z for z in d))
 return min(forward,backward)

def enumerate_cube_edges(H):
 directions={tuple(int(i==j) for i in range(4)) for j in range(4)}
 directions.update(tuple(row) for row in H)
 # Identify parallel directions, including opposite signs.
 canonical=lambda n:min(tuple(n),tuple(-v for v in n))
 directions={canonical(n) for n in directions}
 families=[]
 for n in sorted(directions):
  s=sum(abs(v) for v in n)
  families.append((n,range(-2*s,2*s+1)))
 planes=[(n,k) for n,ks in families for k in ks]
 planes += [(tuple(int(i==j) for i in range(4)),k) for j in range(4) for k in (0,2)]
 edges=set()
 for selected in combinations(families,3):
  ns=[z[0] for z in selected]
  if rref_rank(ns)!=3:continue
  for ks in product(*(z[1] for z in selected)):
   sol=line_solution(ns,ks)
   if sol is None:continue
   x,d=sol
   lo,hi=None,None;valid=True
   for i in range(4):
    if d[i]==0:
     if not 0<=x[i]<=1:valid=False;break
    else:
     t0=-x[i]/d[i];t1=(1-x[i])/d[i]
     l,h=min(t0,t1),max(t0,t1)
     lo=l if lo is None else max(lo,l)
     hi=h if hi is None else min(hi,h)
   if not valid or lo is None or hi is None or lo>=hi:continue
   cuts=set()
   for n,k in planes:
    den=sum(n[i]*d[i] for i in range(4))
    num=Q(k,2)-sum(n[i]*x[i] for i in range(4))
    if den:cuts.add(num/den)
   ts=sorted(t for t in cuts if lo<=t<=hi)
   for t,u in zip(ts,ts[1:]):
    if t>=u:continue
    p=tuple(x[i]+t*d[i] for i in range(4))
    q=tuple(x[i]+u*d[i] for i in range(4))
    if all(0<=z<=1 for z in p+q) and p!=q:edges.add((p,q))
 return edges

def affine(H,a,p):
 return tuple(sum(H[i][j]*p[j] for j in range(4))+Q(a[i],2) for i in range(4))

def main():
 for name,(H,a) in MODELS.items():
  cube=enumerate_cube_edges(H)
  quotient={edge_key(p,q) for p,q in cube}
  # The affine map is linear on each lifted segment. Compare its torus descriptor.
  image=set()
  for p,q in cube:
   P,Qp=affine(H,a,p),affine(H,a,q)
   image.add(edge_key(P,Qp))
  assert quotient==image,(name,len(quotient),len(image),len(image-quotient),len(quotient-image))
  print(f"{name}: {len(cube)} cube segments; {len(quotient)} torus edge descriptors; affine invariant.")
 print("PASS: translation quotient descriptors and affine invariance.")
 print("Interpretation: descriptors identify translated copies of straight segments.")
 print("No full face poset, attaching maps, or chain complex is claimed.")

if __name__=="__main__":main()
